# adb_helper.py
import os, subprocess, threading, shlex

def _run(cmd, timeout=2.5, quiet=True):
    if isinstance(cmd, str):
        cmd = shlex.split(cmd)
    try:
        return subprocess.run(
            cmd,
            stdout=(subprocess.DEVNULL if quiet else None),
            stderr=(subprocess.DEVNULL if quiet else None),
            timeout=timeout,
            check=False
        )
    except Exception as e:
        print(f"[ADB] {_cmd_str(cmd)} -> {type(e).__name__}: {e}")

def _cmd_str(cmd): return " ".join(cmd) if isinstance(cmd, (list, tuple)) else str(cmd)

def _usb_device_present(timeout):
    try:
        out = subprocess.check_output(["adb", "devices"], timeout=timeout).decode("utf-8","ignore")
        return any(line.strip().endswith("\tdevice") for line in out.splitlines()[1:])
    except Exception:
        return False

def _enable_tcpip(port, timeout):
    print(f"[ADB] Enabling tcpip:{port} (if USB is present)")
    _run(["adb", "tcpip", str(port)], timeout=timeout, quiet=False)

def init_from_env_async():
    """
    Env vars:
      JARVIS_SKIP_ADB=1         -> skip all adb work
      JARVIS_DEVICE=IP:PORT     -> e.g. 192.168.1.45:5555
      JARVIS_ADB_PORT=5555      -> tcpip port if enabling via USB (default 5555)
      JARVIS_ADB_TIMEOUT=2.5    -> per-call timeout seconds
      JARVIS_ADB_KILL=1         -> kill-server before connect (optional)
    """
    if os.getenv("JARVIS_SKIP_ADB", "0") == "1":
        print("[ADB] Skipped via JARVIS_SKIP_ADB=1")
        return

    hostport = os.getenv("JARVIS_DEVICE", "").strip()
    if not hostport:
        print("[ADB] No JARVIS_DEVICE set; not attempting Wi-Fi ADB.")
        return

    port = int(os.getenv("JARVIS_ADB_PORT", "5555"))
    timeout = float(os.getenv("JARVIS_ADB_TIMEOUT", "2.5"))
    kill_first = os.getenv("JARVIS_ADB_KILL", "0") == "1"

    def worker():
        try:
            if kill_first:
                _run(["adb", "kill-server"], timeout=timeout)
            _run(["adb", "start-server"], timeout=timeout)

            # If a USB device is present, flip it to tcpip once
            if _usb_device_present(timeout):
                _enable_tcpip(port, timeout)

            print(f"[ADB] Connecting to {hostport} ...")
            _run(["adb", "connect", hostport], timeout=timeout, quiet=False)
            _run(["adb", "devices"], timeout=timeout, quiet=False)
        except Exception as e:
            print(f"[ADB] Background init error: {e}")

    threading.Thread(target=worker, daemon=True).start()
