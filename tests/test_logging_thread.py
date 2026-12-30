import io
import logging

import pytest

from mavsdk.system import _LoggingThread

# mavsdk_server writes each log line to stderr as
#   <color>[hh:mm:ss|Level] <reset>message (file:line)
# (see emit_log() in MAVSDK's cpp/src/mavsdk/core/log.cpp).
BLUE, GREEN, YELLOW, RED, RESET = "\x1b[34m", "\x1b[32m", "\x1b[33m", "\x1b[31m", "\x1b[0m"


def server_line(color, level, message):
    return f"{color}[09:15:02|{level}] {RESET}{message} (mavsdk_impl.cpp:42)\n".encode()


def run_logging_thread(pipe_bytes, caplog):
    logger = logging.getLogger("mavsdk_server_test")
    pipe = io.BytesIO(pipe_bytes)
    with caplog.at_level(logging.DEBUG, logger=logger.name):
        # run() synchronously: no need to start a real thread for parsing
        _LoggingThread(pipe, logger).run()
    return pipe, [(r.levelno, r.getMessage()) for r in caplog.records]


@pytest.mark.parametrize(
    "color, level, expected_level",
    [
        (GREEN, "Debug", logging.DEBUG),
        (BLUE, "Info ", logging.INFO),
        (YELLOW, "Warn ", logging.WARNING),
        (RED, "Error", logging.ERROR),
    ],
)
def test_maps_server_levels_to_python_levels(caplog, color, level, expected_level):
    _, records = run_logging_thread(server_line(color, level, "MAVSDK version: v4.3.0"), caplog)

    assert records == [(expected_level, "MAVSDK version: v4.3.0 (mavsdk_impl.cpp:42)")]


def test_strips_ansi_codes_and_timestamp(caplog):
    _, records = run_logging_thread(server_line(BLUE, "Info ", "Server started"), caplog)

    (_, message) = records[0]
    assert "\x1b" not in message
    assert "09:15:02" not in message
    assert message.startswith("Server started")


def test_unprefixed_lines_are_logged_as_debug(caplog):
    _, records = run_logging_thread(b"Some raw output from mavsdk_server\n", caplog)

    assert records == [(logging.DEBUG, "Some raw output from mavsdk_server")]


def test_skips_empty_and_undecodable_lines(caplog):
    pipe_bytes = (
        b"\n" + b"   \n" + b"\xff\xfe not utf-8\n" + server_line(RED, "Error", "Connection failed")
    )
    _, records = run_logging_thread(pipe_bytes, caplog)

    assert records == [(logging.ERROR, "Connection failed (mavsdk_impl.cpp:42)")]


def test_multiple_lines_keep_order(caplog):
    pipe_bytes = (
        server_line(BLUE, "Info ", "first")
        + server_line(YELLOW, "Warn ", "second")
        + server_line(GREEN, "Debug", "third")
    )
    _, records = run_logging_thread(pipe_bytes, caplog)

    assert [message.split(" ")[0] for _, message in records] == ["first", "second", "third"]
    assert [level for level, _ in records] == [logging.INFO, logging.WARNING, logging.DEBUG]


def test_closes_pipe_when_done(caplog):
    pipe, _ = run_logging_thread(server_line(BLUE, "Info ", "bye"), caplog)

    assert pipe.closed
