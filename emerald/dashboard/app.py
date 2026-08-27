from flask import Flask, render_template, jsonify, request, redirect, session, url_for
import threading
import logging
import os
import json
from functools import wraps

from emerald.core.i18n import Translator

_ = Translator("Dashboard", __file__)

log = logging.getLogger("emerald.dashboard")

DASH_CLIENT_ID = os.environ.get("DASH_CLIENT_ID", "")
DASH_CLIENT_SECRET = os.environ.get("DASH_CLIENT_SECRET", "")
DASH_PORT = int(os.environ.get("DASH_PORT", "2504"))

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
)
app.secret_key = os.environ.get("DASH_SECRET_KEY", "emerald-dashboard-secret-change-me")

_bot_instance = None
_bot_lock = threading.Lock()


def set_bot(bot):
    global _bot_instance
    with _bot_lock:
        _bot_instance = bot


def _get_bot():
    with _bot_lock:
        return _bot_instance


@app.route("/")
def index():
    return render_template(
        "index.html",
        app_name="Emerald Bot",
        theme_color="#50C878",
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "app": "Emerald Bot",
        "version": "3.5.0",
    })


@app.route("/login")
def login():
    if not DASH_CLIENT_ID:
        return jsonify({"error": "DASH_CLIENT_ID not configured"}), 500
    return jsonify({
        "client_id": DASH_CLIENT_ID,
        "redirect_uri": url_for("oauth_callback", _external=True),
    })


@app.route("/oauth/callback")
def oauth_callback():
    return jsonify({"status": "oauth_callback"})


@app.route("/api/guilds")
def api_guilds():
    bot = _get_bot()
    if bot is None:
        return jsonify({"guilds": []})
    guilds = []
    for g in bot.guilds:
        guilds.append({
            "id": str(g.id),
            "name": g.name,
            "icon": str(g.icon.url) if g.icon else None,
        })
    return jsonify({"guilds": guilds})


@app.route("/api/guilds/<guild_id>/modules")
def api_guild_modules(guild_id):
    from emerald.core._cog_manager import ModuleManager, GUILD_MODULES
    try:
        mm = ModuleManager()
        available = set(mm.available_modules())
    except Exception:
        available = set(GUILD_MODULES)
    
    modules = []
    for name in sorted(GUILD_MODULES):
        if name in available:
            modules.append({
                "name": name,
                "type": "guild",
                "enabled": True,
                "can_disable": True,
            })
    
    return jsonify({
        "modules": modules,
        "total": len(modules),
    })


@app.route("/api/guilds/<guild_id>/modules/<module_name>", methods=["POST"])
def api_toggle_module(guild_id, module_name):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    data = request.get_json() or {}
    enabled = data.get("enabled", False)
    
    cache = bot._disabled_cog_cache
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        if enabled:
            loop.run_until_complete(cache.default_enable(module_name))
        else:
            loop.run_until_complete(cache.default_disable(module_name))
            loop.run_until_complete(cache.disable_cog_in_guild(module_name, int(guild_id)))
    finally:
        loop.close()
    return jsonify({"module": module_name, "enabled": enabled})


@app.route("/api/guilds/<guild_id>/modules/<module_name>/settings")
def api_module_settings(guild_id, module_name):
    return jsonify({
        "module": module_name,
        "settings": {},
        "guild_id": guild_id,
    })


@app.route("/api/guilds/<guild_id>/modules/<module_name>/settings", methods=["POST"])
def api_update_module_settings(guild_id, module_name):
    data = request.get_json() or {}
    return jsonify({
        "module": module_name,
        "settings": data,
        "guild_id": guild_id,
        "updated": True,
    })


@app.route("/api/admin/shutdown", methods=["POST"])
def api_admin_shutdown():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(bot.shutdown())
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        loop.close()
    return jsonify({"status": "shutting down"})


@app.route("/api/admin/restart", methods=["POST"])
def api_admin_restart():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(bot.shutdown(restart=True))
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        loop.close()
    return jsonify({"status": "restarting"})


@app.route("/api/admin/sync", methods=["POST"])
def api_admin_sync():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        commands = loop.run_until_complete(bot.tree.sync())
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        loop.close()
    return jsonify({"synced": len(commands)})


@app.route("/api/admin/status")
def api_admin_status():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    guilds = [{"id": str(g.id), "name": g.name} for g in bot.guilds]
    users = set()
    for g in bot.guilds:
        for m in g.members:
            users.add(m.id)
    return jsonify({
        "guilds": guilds,
        "guild_count": len(guilds),
        "user_count": len(users),
        "latency": round(bot.latency * 1000) if bot.latency else None,
        "owner_ids": list(bot.owner_ids),
        "modules_total": len(getattr(bot, '_disabled_cog_cache', {}).__dict__.get('_disabled_in_guild', {})) if hasattr(bot, '_disabled_cog_cache') else 0,
    })


def run_dashboard():
    log.info("Starting Emerald Dashboard on 0.0.0.0:%s", DASH_PORT)
    try:
        app.run(host="0.0.0.0", port=DASH_PORT, debug=False, use_reloader=False)
    except Exception as e:
        log.error("Dashboard error: %s", e)


def start_dashboard_thread():
    t = threading.Thread(target=run_dashboard, daemon=True, name="emerald-dashboard")
    t.start()
    log.info("Dashboard thread started.")
    return t
