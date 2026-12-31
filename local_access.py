"""
Who may use the local servers of Vision AI (:8088 and :8089).

They listen only on 127.0.0.1, but every web page open on this PC can send requests there. Without a check, any site
could look at the camera, change the print speed or pause a print. A request is accepted only from:

  - a program of this PC, an address typed by hand, or a page served by this PC;
  - the panel in Creality Print. Its page is a local file, so its origin is "null", and any site can have that origin
    too, for example in a sandboxed frame. What a site cannot choose is the browser that opens it: the request must
    carry the name that Creality Print gives to its browser, or come from a process of Creality Print.

Uses only the Python standard library.
"""

from __future__ import annotations

import os
import re
import socket
import time
from typing import Dict, Mapping, Optional, Set, Tuple

import cp_lifecycle

_LOCAL_HOST_RE = re.compile(r"^(127\.0\.0\.1|localhost)(:\d{1,5})?$", re.IGNORECASE)
_LOCAL_ORIGIN_RE = re.compile(r"^https?://(127\.0\.0\.1|localhost)(:\d{1,5})?$", re.IGNORECASE)
_PANEL_BROWSER_NAME = "creality-slicer/"
_PANEL_BROWSER_PROCESS = "msedgewebview2.exe"

_REMEMBER_SECONDS = 30.0

_known_processes: Dict[int, Tuple[float, bool]] = {}
_noted_refusals: Set[str] = set()


def is_allowed(headers: Mapping[str, str], client_port: int, server_port: int) -> bool:
    """True if a request comes from this PC and not from a page of another site."""
    allowed = _check(headers, client_port, server_port)
    if not allowed:
        _note_refusal(headers)
    return allowed


def cors_headers(headers: Mapping[str, str]) -> Dict[str, str]:
    """Let the caller read the answer, after is_allowed(). Never "*": the answer can be a picture of the camera."""
    answer = {"Vary": "Origin"}
    origin = (headers.get("Origin") or "").strip()
    if origin:
        answer["Access-Control-Allow-Origin"] = origin
    return answer


def _check(headers: Mapping[str, str], client_port: int, server_port: int) -> bool:
    # A site can make its own name point to 127.0.0.1 and look like a local page. Host still has that name.
    if not _LOCAL_HOST_RE.match((headers.get("Host") or "127.0.0.1").strip()):
        return False

    origin = (headers.get("Origin") or "").strip()
    if origin and origin != "null" and not origin.startswith("file://"):
        return bool(_LOCAL_ORIGIN_RE.match(origin))

    # Pictures and links have no origin, but the browser tells that they are in a page of another site.
    if not origin and (headers.get("Sec-Fetch-Site") or "none").lower() in ("none", "same-origin", "same-site"):
        return True

    if _PANEL_BROWSER_NAME in (headers.get("User-Agent") or "").lower():
        return True
    return _is_creality_print(_connection_owner(client_port, server_port))


def _is_creality_print(pid: Optional[int]) -> bool:
    """Same as _descends_from_creality_print(), remembered for a while: the panel sends some requests every second."""
    if not pid:
        return False
    now = time.monotonic()
    until, answer = _known_processes.get(pid, (0.0, False))
    if now >= until:
        answer = _descends_from_creality_print(pid)
        if len(_known_processes) > 50:
            _known_processes.clear()
        _known_processes[pid] = (now + _REMEMBER_SECONDS, answer)
    return answer


def _descends_from_creality_print(pid: Optional[int]) -> bool:
    """True for the browser inside Creality Print, and for Creality Print itself."""
    processes = {number: (parent, exe) for number, parent, exe in cp_lifecycle.list_processes()}
    for _ in range(8):
        parent, exe = processes.get(pid, (None, ""))
        if exe in cp_lifecycle.CREALITY_PROCESS_NAMES:
            return True
        # Chrome or Opera can be children of Creality Print too, when a link was opened from there.
        if exe != _PANEL_BROWSER_PROCESS:
            return False
        pid = parent
    return False


def _note_refusal(headers: Mapping[str, str]) -> None:
    """Write each refused site once in the log, to recognise a mistake."""
    origin = ascii(headers.get("Origin") or headers.get("Host") or "")
    if origin not in _noted_refusals and len(_noted_refusals) < 20:
        _noted_refusals.add(origin)
        print(f"[Access] Request refused: origin {origin}, browser {ascii(headers.get('User-Agent') or '')}", flush=True)


if os.name == "nt":
    import ctypes
    from ctypes import wintypes

    _ERROR_INSUFFICIENT_BUFFER = 122
    _TCP_TABLE_OWNER_PID_CONNECTIONS = 4

    class _TcpRow(ctypes.Structure):
        _fields_ = [
            ("state", wintypes.DWORD),
            ("local_addr", wintypes.DWORD),
            ("local_port", wintypes.DWORD),
            ("remote_addr", wintypes.DWORD),
            ("remote_port", wintypes.DWORD),
            ("pid", wintypes.DWORD),
        ]

    _get_tcp_table = ctypes.WinDLL("iphlpapi").GetExtendedTcpTable
    _get_tcp_table.argtypes = [
        ctypes.c_void_p,
        ctypes.POINTER(wintypes.DWORD),
        wintypes.BOOL,
        wintypes.ULONG,
        ctypes.c_int,
        wintypes.ULONG,
    ]
    _get_tcp_table.restype = wintypes.DWORD


def _connection_owner(client_port: int, server_port: int) -> Optional[int]:
    """Process that opened the connection from `client_port` to `server_port` on this PC."""
    if os.name != "nt":
        return None

    size = wintypes.DWORD(0)
    table = None
    for _ in range(5):
        result = _get_tcp_table(
            table, ctypes.byref(size), False, socket.AF_INET, _TCP_TABLE_OWNER_PID_CONNECTIONS, 0
        )
        if result != _ERROR_INSUFFICIENT_BUFFER:
            break
        # Some room for the connections opened in the meantime.
        size.value += 40 * ctypes.sizeof(_TcpRow)
        table = ctypes.create_string_buffer(size.value)
    if result != 0 or table is None:
        return None

    count = wintypes.DWORD.from_buffer(table).value
    rows = (_TcpRow * count).from_buffer(table, ctypes.sizeof(wintypes.DWORD))
    for row in rows:
        if (
            socket.ntohs(row.local_port & 0xFFFF) == client_port
            and socket.ntohs(row.remote_port & 0xFFFF) == server_port
        ):
            return int(row.pid)
    return None
