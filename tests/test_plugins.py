"""
Smoke tests for the generated plugin bindings.

These need no running mavsdk_server. They are meant to catch problems in the
generated code, e.g. in the automated "Go to version vX.Y.Z" PRs: a proto that
was not generated, bindings left behind for a proto that no longer exists, or
struct/enum conversions that no longer round-trip. (Wiring of the plugins into
System is covered in test_system.py.)
"""

import importlib
import inspect
from enum import Enum
from pathlib import Path

import pytest
from google.protobuf.descriptor import FieldDescriptor


REPO_ROOT = Path(__file__).resolve().parent.parent
PROTOS_DIR = REPO_ROOT / "proto" / "protos"
PACKAGE_DIR = REPO_ROOT / "mavsdk"

# Generated from proto/protos/mavsdk_options.proto, but it only defines
# options used by the other protos: not a plugin.
NOT_PLUGINS = {"mavsdk_options"}

# Generated modules that are still shipped although their proto no longer
# exists in proto/protos (and mavsdk_server no longer implements them).
# Remove entries here once the stale module is deleted.
KNOWN_STALE_PLUGINS = {"tracking_server"}


def generated_plugins():
    """Plugin names that have generated bindings in mavsdk/."""
    names = (path.name[: -len("_pb2_grpc.py")] for path in PACKAGE_DIR.glob("*_pb2_grpc.py"))
    return sorted(set(names) - NOT_PLUGINS)


def proto_plugins():
    """Plugin names defined in the proto submodule (None if not checked out)."""
    if not PROTOS_DIR.is_dir():
        return None
    return sorted(
        path.name for path in PROTOS_DIR.iterdir() if (path / f"{path.name}.proto").is_file()
    )


PLUGINS = generated_plugins()


def test_found_generated_plugins():
    # Guard against the glob silently matching nothing.
    assert len(PLUGINS) > 30
    assert "telemetry" in PLUGINS


def test_every_proto_has_generated_bindings():
    protos = proto_plugins()
    if protos is None:
        pytest.skip("proto submodule not checked out")

    missing = sorted(set(protos) - set(PLUGINS))
    assert missing == [], f"protos without generated bindings (run run_protoc.sh): {missing}"


def test_no_unexpected_stale_bindings():
    protos = proto_plugins()
    if protos is None:
        pytest.skip("proto submodule not checked out")

    stale = set(PLUGINS) - set(protos)
    unexpected = sorted(stale - KNOWN_STALE_PLUGINS)
    assert unexpected == [], (
        f"generated bindings without a proto in proto/protos, delete them: {unexpected}"
    )


def _is_repeated(field):
    # FieldDescriptor.label was removed in newer protobuf releases.
    if hasattr(field, "is_repeated"):
        return field.is_repeated
    return field.label == FieldDescriptor.LABEL_REPEATED


def _populate(message, counter=None):
    """Give every field of a protobuf message a distinct, non-default value.

    Distinct values make a conversion that swaps or drops fields fail the
    round trip, which all-default (zero) messages would not.
    """
    counter = counter if counter is not None else iter(range(1, 1_000_000))
    for field in message.DESCRIPTOR.fields:
        if field.type == FieldDescriptor.TYPE_MESSAGE:
            if _is_repeated(field):
                _populate(getattr(message, field.name).add(), counter)
            else:
                _populate(getattr(message, field.name), counter)
            continue

        n = next(counter)
        if field.type == FieldDescriptor.TYPE_ENUM:
            values = field.enum_type.values
            value = values[n % len(values)].number
        elif field.type == FieldDescriptor.TYPE_BOOL:
            value = True
        elif field.type == FieldDescriptor.TYPE_STRING:
            value = f"value-{n}"
        elif field.type == FieldDescriptor.TYPE_BYTES:
            value = bytes([n % 256])
        elif field.type in (FieldDescriptor.TYPE_FLOAT, FieldDescriptor.TYPE_DOUBLE):
            value = n + 0.5  # exactly representable as float32
        else:
            value = n

        if _is_repeated(field):
            getattr(message, field.name).append(value)
        else:
            setattr(message, field.name, value)
    return message


def _structs_and_enums(module):
    """Top-level generated classes that convert to/from a protobuf type."""
    for _, cls in inspect.getmembers(module, inspect.isclass):
        if cls.__module__ == module.__name__ and hasattr(cls, "translate_from_rpc"):
            yield cls


@pytest.mark.parametrize("name", PLUGINS)
def test_struct_conversions_round_trip(name):
    module = importlib.import_module(f"mavsdk.{name}")
    pb2 = importlib.import_module(f"mavsdk.{name}_pb2")

    checked = 0
    for cls in _structs_and_enums(module):
        if issubclass(cls, Enum):
            for member in cls:
                assert cls.translate_from_rpc(member.translate_to_rpc()) == member
            checked += 1
            continue

        rpc_cls = getattr(pb2, cls.__name__, None)
        if rpc_cls is None:
            continue

        # protobuf -> Python -> protobuf must give back the same message.
        original = _populate(rpc_cls())
        converted = rpc_cls()
        cls.translate_from_rpc(original).translate_to_rpc(converted)
        assert converted == original, cls.__name__
        checked += 1

    assert checked > 0, f"no struct or enum conversions found in mavsdk.{name}"
