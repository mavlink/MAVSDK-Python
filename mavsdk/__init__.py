# -*- coding: utf-8 -*-

import asyncio
import importlib
import importlib.metadata
import warnings
from typing import Optional

from .system import System, MavsdkServerExitedError

# Written by setup.py at build time. Absent when running from a source checkout,
# in which case there is nothing to warn about and no version to report.
try:
    _dist_name: Optional[str] = importlib.import_module("._dist", __name__).DIST_NAME
except ImportError:
    _dist_name = None

# Version of the installed distribution, as shown by `pip show`, e.g. "4.3.0".
# The bundled mavsdk_server has the same version; it logs it on startup
# ("MAVSDK version: v4.3.0").
try:
    __version__ = importlib.metadata.version(_dist_name) if _dist_name else "unknown"
except importlib.metadata.PackageNotFoundError:
    __version__ = "unknown"

if _dist_name == "mavsdk":
    # A FutureWarning rather than a DeprecationWarning: the latter is filtered
    # out by default unless it is raised from __main__, which would hide this
    # from exactly the people who need to see it.
    warnings.warn(
        "The 'mavsdk' package has been renamed to 'mavsdk-grpc'. This is the "
        "last release of the gRPC wrapper under the 'mavsdk' name: that name "
        "now refers to the native MAVSDK binding, which has a different API.\n"
        "  To carry on with this API, install 'mavsdk-grpc' and use "
        "'import mavsdk_grpc as mavsdk'. The code is identical, development "
        "continues there (including releases for MAVSDK v4), and it installs "
        "under a separate import name so it cannot collide with the native "
        "binding.\n"
        "  To freeze instead, pin 'mavsdk<4' (no further updates).\n"
        "  To migrate, see https://mavsdk.mavlink.io/main/en/python/migration.html",
        FutureWarning,
        stacklevel=2,
    )

# Do asyncio specific initialization
try:
    # Try to import uvloop, provides _MUCH_ better performance compared to the
    # standard unix selector event loop
    import uvloop  # type: ignore[import-not-found]

    asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
except ImportError:
    # No uvloop installed on the system; the default eventloop works as well!
    pass
