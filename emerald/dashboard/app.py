from flask import Flask, render_template, jsonify, request, redirect, session, url_for
import threading
import logging
import os
import json
import asyncio
import time
import io
import sys
from datetime import datetime
from functools import wraps

import aiohttp
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from emerald.core.i18n import Translator

_ = Translator("Dashboard", __file__)

log = logging.getLogger("emerald.dashboard")

DASH_CLIENT_ID = os.environ.get("DASH_CLIENT_ID", "")
DASH_CLIENT_SECRET = os.environ.get("DASH_CLIENT_SECRET", "")
DASH_PORT = int(os.environ.get("DASH_PORT", "2504"))
OWNER_ID = os.environ.get("OWNER_ID", "")

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
)
app.secret_key = os.environ.get("DASH_SECRET_KEY", "emerald-dashboard-secret-change-me")

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.session_protection = "strong"


class DashboardUser(UserMixin):
    """User class for Flask-Login."""

    def __init__(self, user_id, username, avatar=None):
        self.id = str(user_id)
        self.username = username
        self.avatar = avatar

    def get_id(self):
        return self.id

    @property
    def is_owner(self):
        return self.id == OWNER_ID


# Store logged-in users in memory (user_id -> DashboardUser)
_login_users = {}


@login_manager.user_loader
def load_user(user_id):
    """Load user from session."""
    return _login_users.get(user_id)


def owner_required(f):
    """Decorator to require owner access."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({"error": "Authentication required"}), 401
        if not current_user.is_owner:
            return jsonify({"error": "Owner access required"}), 403
        return f(*args, **kwargs)
    return decorated_function


def guild_admin_required(f):
    """Decorator to require guild admin access."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({"error": "Authentication required"}), 401
        # Owner always has access
        if current_user.is_owner:
            return f(*args, **kwargs)
        # Check guild admin permission
        guild_id = kwargs.get("guild_id")
        if guild_id:
            bot = _get_bot()
            if bot:
                guild = bot.get_guild(int(guild_id))
                if guild:
                    member = guild.get_member(int(current_user.id))
                    if member and member.guild_permissions.administrator:
                        return f(*args, **kwargs)
        return jsonify({"error": "Guild admin access required"}), 403
    return decorated_function

_bot_instance = None
_bot_lock = threading.Lock()

# In-memory log buffer for live log viewer
_log_buffer = []
_log_buffer_lock = threading.Lock()
_MAX_LOG_BUFFER = 1000

# Sync status tracking
_sync_status = {}
_sync_status_lock = threading.Lock()


def set_bot(bot):
    global _bot_instance
    with _bot_lock:
        _bot_instance = bot


def _get_bot():
    with _bot_lock:
        return _bot_instance


class LogCapture(logging.Handler):
    def emit(self, record):
        msg = self.format(record)
        with _log_buffer_lock:
            _log_buffer.append(msg)
            if len(_log_buffer) > _MAX_LOG_BUFFER:
                _log_buffer.pop(0)


# Attach log capture to emerald logger
emerald_logger = logging.getLogger("emerald")
emerald_logger.addHandler(LogCapture())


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


@app.route("/health/detailed")
def health_detailed():
    bot = _get_bot()
    if bot is None:
        return jsonify({"status": "error", "message": "Bot not ready"}), 503
    
    import psutil
    proc = psutil.Process()
    mem_info = proc.memory_info()
    
    modules_loaded = list(bot.extensions.keys()) if bot.extensions else []
    modules_disabled = []
    if hasattr(bot, '_disabled_cog_cache'):
        modules_disabled = list(getattr(bot._disabled_cog_cache, '_disabled_in_guild', {}).keys())
    
    return jsonify({
        "status": "ok",
        "app": "Emerald Bot",
        "version": "3.5.0",
        "uptime": str(datetime.utcnow() - bot._uptime) if hasattr(bot, '_uptime') and bot._uptime else None,
        "guilds": len(bot.guilds),
        "users": len(set(m for g in bot.guilds for m in g.members)),
        "latency_ms": round(bot.latency * 1000) if bot.latency else None,
        "modules_loaded": modules_loaded,
        "modules_disabled": modules_disabled,
        "memory_rss_mb": round(mem_info.rss / 1024 / 1024, 1),
        "memory_vms_mb": round(mem_info.vms / 1024 / 1024, 1),
        "cpu_percent": round(proc.cpu_percent(interval=0.1), 1),
        "discord_ws_connected": bot.ws is not None if hasattr(bot, 'ws') else None,
    })


@app.route("/login")
def login():
    if not DASH_CLIENT_ID:
        return jsonify({"error": "DASH_CLIENT_ID not configured"}), 500
    scope = "identify"
    redirect_uri = url_for("oauth_callback", _external=True)
    oauth_url = (
        f"https://discord.com/api/oauth2/authorize"
        f"?client_id={DASH_CLIENT_ID}"
        f"&redirect_uri={redirect_uri}"
        f"&response_type=code"
        f"&scope={scope}"
    )
    return redirect(oauth_url)


@app.route("/oauth/callback")
def oauth_callback():
    code = request.args.get("code")
    if not code:
        return jsonify({"error": "No code provided"}), 400
    
    redirect_uri = url_for("oauth_callback", _external=True)
    data = {
        "client_id": DASH_CLIENT_ID,
        "client_secret": DASH_CLIENT_SECRET,
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": redirect_uri,
    }
    
    import requests
    try:
        token_resp = requests.post("https://discord.com/api/oauth2/token", data=data)
        token_resp.raise_for_status()
        token_json = token_resp.json()
        access_token = token_json.get("access_token")
        
        headers = {"Authorization": f"Bearer {access_token}"}
        user_resp = requests.get("https://discord.com/api/users/@me", headers=headers)
        user_resp.raise_for_status()
        user_data = user_resp.json()
        
        user_id = str(user_data.get("id"))
        username = user_data.get("username", "Unknown")
        avatar = user_data.get("avatar")
        
        # Create Flask-Login user
        user = DashboardUser(user_id, username, avatar)
        _login_users[user_id] = user
        login_user(user)
        
        return redirect("/")
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/auth/check")
@login_required
def api_auth_check():
    bot = _get_bot()
    is_owner = False
    if bot:
        is_owner = current_user.is_owner
    
    return jsonify({
        "authenticated": True,
        "user": {
            "id": current_user.id,
            "username": current_user.username,
            "avatar": current_user.avatar,
        },
        "is_owner": is_owner,
    })


@app.route("/api/auth/logout", methods=["POST"])
@login_required
def api_auth_logout():
    user_id = current_user.id
    _login_users.pop(user_id, None)
    logout_user()
    return jsonify({"status": "logged out"})


@app.route("/api/guilds")
@guild_admin_required
def api_guilds():
    bot = _get_bot()
    if bot is None:
        return jsonify({"guilds": []})
    guilds = []
    for g in bot.guilds:
        # Owner sees all guilds
        if current_user.is_owner:
            guilds.append({
                "id": str(g.id),
                "name": g.name,
                "icon": str(g.icon.url) if g.icon else None,
            })
        else:
            # Non-owner: only guilds where user is admin
            member = g.get_member(int(current_user.id))
            if member and member.guild_permissions.administrator:
                guilds.append({
                    "id": str(g.id),
                    "name": g.name,
                    "icon": str(g.icon.url) if g.icon else None,
                })
    return jsonify({"guilds": guilds})


@app.route("/api/guilds/<guild_id>/modules")
@guild_admin_required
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
                "settings_url": f"/api/guilds/{guild_id}/modules/{name}/settings",
            })
    
    return jsonify({
        "modules": modules,
        "total": len(modules),
    })


@app.route("/api/guilds/<guild_id>/modules/<module_name>", methods=["POST"])
@guild_admin_required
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
@guild_admin_required
def api_module_settings(guild_id, module_name):
    bot = _get_bot()
    settings = {}
    if bot:
        cog = bot.get_cog(module_name)
        if cog and hasattr(cog, 'config'):
            try:
                import asyncio
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                try:
                    guild_config = loop.run_until_complete(cog.config.guild(bot.get_guild(int(guild_id))).all())
                    settings = {k: str(v) for k, v in guild_config.items()}
                finally:
                    loop.close()
            except Exception:
                pass
    return jsonify({
        "module": module_name,
        "settings": settings,
        "guild_id": guild_id,
    })


@app.route("/api/guilds/<guild_id>/modules/<module_name>/settings", methods=["POST"])
@guild_admin_required
def api_update_module_settings(guild_id, module_name):
    data = request.get_json() or {}
    return jsonify({
        "module": module_name,
        "settings": data,
        "guild_id": guild_id,
        "updated": True,
    })


@app.route("/api/guilds/<guild_id>/locale", methods=["GET", "POST"])
@guild_admin_required
def api_guild_locale(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    if request.method == "GET":
        locale = "en-US"
        try:
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                locale = loop.run_until_complete(bot._config.guild_from_id(int(guild_id)).locale()) or "en-US"
            finally:
                loop.close()
        except Exception:
            pass
        return jsonify({"guild_id": guild_id, "locale": locale})
    
    if request.method == "POST":
        data = request.get_json() or {}
        locale = data.get("locale", "en-US")
        try:
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                loop.run_until_complete(bot._config.guild_from_id(int(guild_id)).locale.set(locale))
            finally:
                loop.close()
            return jsonify({"guild_id": guild_id, "locale": locale, "updated": True})
        except Exception as e:
            return jsonify({"error": str(e)}), 500


@app.route("/api/admin/status")
@owner_required
def api_admin_status():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guilds = [{"id": str(g.id), "name": g.name, "icon": str(g.icon.url) if g.icon else None} for g in bot.guilds]
    users = set()
    for g in bot.guilds:
        for m in g.members:
            users.add(m.id)
    
    modules_loaded = list(bot.extensions.keys()) if bot.extensions else []
    
    return jsonify({
        "guilds": guilds,
        "guild_count": len(guilds),
        "user_count": len(users),
        "latency": round(bot.latency * 1000) if bot.latency else None,
        "owner_ids": [str(uid) for uid in bot.owner_ids],
        "modules_total": len(modules_loaded),
        "modules_loaded": modules_loaded,
        "uptime": str(datetime.utcnow() - bot._uptime) if hasattr(bot, '_uptime') and bot._uptime else None,
    })


@app.route("/api/admin/shutdown", methods=["POST"])
@owner_required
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
@owner_required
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
@owner_required
def api_admin_sync():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    import asyncio
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        commands = loop.run_until_complete(bot.tree.sync())
        with _sync_status_lock:
            _sync_status["last_sync"] = datetime.utcnow().isoformat()
            _sync_status["synced_commands"] = len(commands)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        loop.close()
    return jsonify({"synced": len(commands)})


@app.route("/api/admin/sync/status")
@owner_required
def api_admin_sync_status():
    with _sync_status_lock:
        return jsonify(_sync_status)


@app.route("/api/admin/appearance", methods=["GET", "POST"])
@owner_required
def api_admin_appearance():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    if request.method == "GET":
        return jsonify({
            "bot_name": bot.user.display_name if bot.user else "Emerald Bot",
            "activity_type": "playing",
            "activity_name": "Emerald Bot",
            "bot_color_primary": "#50C878",
            "bot_color_secondary": "#2E8B57",
            "bot_icon": "/static/emerald.png",
        })
    
    if request.method == "POST":
        data = request.get_json() or {}
        import asyncio
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            if "bot_name" in data:
                loop.run_until_complete(bot._config.bot_name.set(data["bot_name"]))
            if "activity_type" in data and "activity_name" in data:
                loop.run_until_complete(bot._config.activity_type.set(data["activity_type"]))
                loop.run_until_complete(bot._config.activity_name.set(data["activity_name"]))
                try:
                    from emerald.core._events import _apply_bot_appearance
                    loop.run_until_complete(_apply_bot_appearance(bot))
                except Exception:
                    pass
            if "bot_color_primary" in data:
                loop.run_until_complete(bot._config.bot_color_primary.set(data["bot_color_primary"]))
            if "bot_color_secondary" in data:
                loop.run_until_complete(bot._config.bot_color_secondary.set(data["bot_color_secondary"]))
        finally:
            loop.close()
        return jsonify({"updated": True, "settings": data})


@app.route("/api/admin/invite")
@owner_required
def api_admin_invite():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    scopes = ("bot", "applications.commands")
    permissions = discord.Permissions(administrator=True)
    invite_url = discord.utils.oauth_url(bot.application_id, scopes=scopes, permissions=permissions)
    return jsonify({
        "invite_url": invite_url,
        "scopes": list(scopes),
        "permissions": permissions.value,
    })


@app.route("/api/admin/logs")
@owner_required
def api_admin_logs():
    with _log_buffer_lock:
        logs = list(_log_buffer)
    return jsonify({
        "logs": logs[-100:],
        "total": len(logs),
    })


@app.route("/api/admin/locales")
@owner_required
def api_admin_locales():
    from emerald.core._i18n import SUPPORTED_LOCALES
    return jsonify({
        "locales": [
            {"code": code, "name": name}
            for code, name in SUPPORTED_LOCALES.items()
        ]
    })


@app.route("/api/guilds/<guild_id>/locales")
@guild_admin_required
def api_guild_locales(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guild = bot.get_guild(int(guild_id))
    if not guild:
        return jsonify({"error": "Guild not found"}), 404
    
    current_locale = "en-US"
    try:
        import asyncio
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            current_locale = loop.run_until_complete(bot._config.guild_from_id(int(guild_id)).locale()) or "en-US"
        finally:
            loop.close()
    except Exception:
        pass
    
    return jsonify({
        "guild_id": guild_id,
        "current_locale": current_locale,
        "available_locales": [
            {"code": "en-US", "name": "English (US)"},
            {"code": "de-DE", "name": "German"},
            {"code": "fr-FR", "name": "French"},
            {"code": "es-ES", "name": "Spanish"},
            {"code": "en-GB", "name": "English (UK)"},
        ]
    })


@app.route("/api/modules/dependencies")
@login_required
def api_module_dependencies():
    from emerald.core._cog_manager import GUILD_MODULES
    dependencies = {
        "modlog": ["mod"],
        "mutes": ["mod"],
        "warnings": ["mod"],
        "filter": ["mod"],
        "reports": ["mod"],
        "image": ["general"],
        "streams": ["general"],
        "customcom": ["general"],
        "cleanup": ["mod"],
    }
    return jsonify({
        "dependencies": dependencies,
        "modules": list(GUILD_MODULES),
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
