"""Compile and load `_search.c`. The library is built with the system C compiler on first use and
cached under ~/.cache/cipherkit by the hash of the source."""
from __future__ import annotations

import ctypes
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile

_SOURCE = os.path.join(os.path.dirname(__file__), "_search.c")
_lib = None


class CompilerMissing(RuntimeError):
    pass


def library() -> ctypes.CDLL:
    global _lib
    if _lib is not None:
        return _lib
    with open(_SOURCE, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()[:16]
    cache = os.path.join(os.environ.get("XDG_CACHE_HOME") or os.path.expanduser("~/.cache"), "cipherkit")
    path = os.path.join(cache, f"search-{digest}-{sys.platform}-{os.uname().machine}.so")
    if not os.path.exists(path):
        cc = os.environ.get("CC") or shutil.which("cc") or shutil.which("clang") or shutil.which("gcc")
        if not cc:
            raise CompilerMissing("this search needs a C compiler (cc, clang or gcc)")
        os.makedirs(cache, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=cache, suffix=".so")
        os.close(fd)
        cmd = [cc, "-O3", "-shared", "-fPIC", "-o", tmp, _SOURCE, "-lm"]
        envs = [None]
        # A macOS SDK newer than the installed linker fails to link; the unversioned one works.
        sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX.sdk"
        if sys.platform == "darwin" and "SDKROOT" not in os.environ and os.path.exists(sdk):
            envs.append({**os.environ, "SDKROOT": sdk})
        try:
            for env in envs:
                run = subprocess.run(cmd, capture_output=True, text=True, env=env)
                if run.returncode == 0:
                    break
            else:
                raise RuntimeError(f"could not compile {_SOURCE}:\n{run.stderr}")
            os.replace(tmp, path)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
    lib = ctypes.CDLL(path)
    ints, floats, doubles, octets = (
        ctypes.POINTER(t) for t in (ctypes.c_int, ctypes.c_float, ctypes.c_double, ctypes.c_uint8)
    )
    lib.homophonic_solve.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ints, floats, ints, ints, ctypes.c_int, ctypes.c_int,
        ctypes.c_double, ctypes.c_double, ctypes.c_uint64, ints, doubles,
    ]
    lib.homophonic_solve.restype = ctypes.c_int
    lib.shifted_solve.argtypes = [ctypes.c_int] * 4 + [ints, floats, ints, ints, ints, ctypes.c_int, ints, doubles]
    lib.shifted_solve.restype = ctypes.c_int
    lib.syllabic_solve.argtypes = [ctypes.c_int] * 3 + [ints, octets, ints, ints, ints, ctypes.c_int, ctypes.c_int]
    lib.syllabic_solve.argtypes += [ctypes.c_double, ctypes.c_double, ctypes.c_uint64, ints, doubles]
    lib.syllabic_solve.restype = ctypes.c_int
    lib.unit_table.argtypes = [ctypes.c_int, ctypes.c_long, ints, ctypes.c_double, octets]
    lib.unit_table.restype = ctypes.c_int
    _lib = lib
    return lib
