import json
import os
import subprocess
import sys
import threading
import time
import asyncio
from datetime import datetime

print("[main.py] ALIVE - Emerald Bot starting", flush=True)

BASE = "/home/container"

# -------------------------------------------------
# .env laden
# -------------------------------------------------
def load_env(path):
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))

load_env(os.path.join(BASE, ".env"))

TOKEN = os.environ.get("TOKEN", "")
OWNER_ID = os.environ.get("OWNER_ID", "")
CLIENT_ID = os.environ.get("CLIENT_ID", "")
DASH_CLIENT_ID = os.environ.get("DASH_CLIENT_ID", "")
DASH_CLIENT_SECRET = os.environ.get("DASH_CLIENT_SECRET", "")
GLOBAL_ADMIN_ID = os.environ.get("GLOBAL_ADMIN_ID", "")
DASH_PORT = int(os.environ.get("DASH_PORT", "2504"))

def add_local_paths():
    lib = os.path.join(BASE, ".local", "lib")
    if os.path.isdir(lib):
        for name in sorted(os.listdir(lib)):
            sp = os.path.join(lib, name, "site-packages")
            if os.path.isdir(sp) and sp not in sys.path:
                sys.path.insert(0, sp)

add_local_paths()

def fail(msg):
    print("[main.py] ERROR:", msg, flush=True)
    sys.exit(1)

if not TOKEN:
    fail("TOKEN fehlt (.env).")
if not OWNER_ID or not OWNER_ID.isdigit():
    fail("OWNER_ID fehlt oder ist nicht numerisch (.env).")

# -------------------------------------------------
# Emerald installieren
# -------------------------------------------------
def ensure_emerald():
    try:
        import emerald
        if "site-packages" in os.path.realpath(emerald.__file__):
            return True
    except ImportError:
        pass
    print("[main.py] Installiere Emerald Bot ...", flush=True)
    rc = subprocess.call([sys.executable, "-m", "pip", "install", "-U",
        "--prefix", os.path.join(BASE, ".local"), "."])
    if rc != 0:
        return False
    add_local_paths()
    try:
        import emerald
        return True
    except ImportError:
        return False

if not ensure_emerald():
    fail("Emerald Bot konnte nicht installiert werden.")

# -------------------------------------------------
# TagScript-Fix
# -------------------------------------------------
subprocess.call([sys.executable, "-m", "pip", "uninstall", "-y", "TagScriptEngine", "TagScript"])
subprocess.call([sys.executable, "-m", "pip", "install",
    "--prefix", os.path.join(BASE, ".local"), "--no-deps", "TagScript==2.6.4", "pyparsing"])

# -------------------------------------------------
# Dashboard-Thread
# -------------------------------------------------
def dashboard_thread():
    log_path = "/home/container/reddash.log"
    def log(msg):
        ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{ts}] [dashboard-thread] {msg}"
        print(line, flush=True)
        try:
            with open(log_path, "a", encoding="utf-8") as f:
                f.write(line + "\n")
        except Exception:
            pass

    log("Warte 30s auf Bot/RPC...")
    time.sleep(30)

    try:
        from reddash.app.app import FlaskApp
        log("FlaskApp importiert.")
    except Exception as e:
        log(f"Import-Fehler: {type(e).__name__}: {e}")
        return

    async def _run_all():
        try:
            app = FlaskApp(
                cog=None,
                host="0.0.0.0",
                port=DASH_PORT,
                rpc_port=6133,
                interval=15,
                dev=False
            )
            log("FlaskApp erstellt, starte create_app...")
            await app.create_app()
            log("create_app erfolgreich, starte run_app...")
            await app.run_app()
        except Exception as e:
            import traceback
            log(f"FEHLER: {type(e).__name__}: {e}")
            log(traceback.format_exc())

    asyncio.run(_run_all())

t = threading.Thread(target=dashboard_thread, daemon=True, name="dashboard")
t.start()
print("[main.py] Dashboard-Thread gestartet.", flush=True)

# -------------------------------------------------
# Bot starten
# -------------------------------------------------
def start_bot():
    from importlib.metadata import distribution
    dist = distribution("emerald-bot")
    ep = next(e for e in dist.entry_points if e.name == "emerald")
    emerald_main = ep.load()

    params = getattr(emerald_main, "params", None)
    names = {p.name for p in params} if params else None

    argv = ["emerald"]
    def add(arg_name, flag, value=None):
        if names is None or arg_name in names:
            argv.append(flag)
            if value is not None:
                argv.append(value)

    add("no_prompt", "--no-prompt")
    add("rpc", "--rpc")
    add("token", "--token", TOKEN)
    if names is None or "prefix" in names:
        argv.extend(["--prefix", "!"])

    if names is None or "owner" in names:
        add("owner", "--owner", OWNER_ID)

    if CLIENT_ID:
        add("client_id", "--client-id", CLIENT_ID)

    if DASH_CLIENT_ID:
        add("dash-client-id", "--dash-client-id", DASH_CLIENT_ID)

    if DASH_CLIENT_SECRET:
        add("dash-client-secret", "--dash-client-secret", DASH_CLIENT_SECRET)

    if GLOBAL_ADMIN_ID:
        add("global-admin-id", "--global-admin-id", GLOBAL_ADMIN_ID)

    masked = ["***" if a == TOKEN else a for a in argv]
    print("[main.py] Starte Bot:", " ".join(masked), flush=True)

    sys.argv = argv
    emerald_main()

start_bot()
