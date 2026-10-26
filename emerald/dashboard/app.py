from flask import Flask, render_template, jsonify, request, redirect, session, url_for, send_from_directory
import threading
import logging
import os
import json
import asyncio
import time
import io
import sys
from datetime import datetime, timedelta
from functools import wraps
from collections import defaultdict
import uuid

import aiohttp
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_socketio import SocketIO, emit, join_room, leave_room
from emerald.core.i18n import Translator

_ = Translator("Dashboard", __file__)

log = logging.getLogger("emerald.dashboard")

DASH_CLIENT_ID = os.environ.get("DASH_CLIENT_ID", "")
DASH_CLIENT_SECRET = os.environ.get("DASH_CLIENT_SECRET", "")
DASH_PORT = int(os.environ.get("DASH_PORT", "2504"))
OWNER_ID = os.environ.get("OWNER_ID", "")
DASH_SECRET_KEY = os.environ.get("DASH_SECRET_KEY", "emerald-dashboard-secret-change-me")

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates",
)
app.secret_key = DASH_SECRET_KEY
app.config['SECRET_KEY'] = DASH_SECRET_KEY

# SocketIO for real-time updates
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading', logger=False, engineio_logger=False)

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.session_protection = "strong"


class DashboardUser(UserMixin):
    """User class for Flask-Login."""

    def __init__(self, user_id, username, avatar=None, discriminator=None, global_name=None):
        self.id = str(user_id)
        self.username = username
        self.avatar = avatar
        self.discriminator = discriminator
        self.global_name = global_name

    def get_id(self):
        return self.id

    @property
    def is_owner(self):
        return self.id == OWNER_ID

    @property
    def display_name(self):
        return self.global_name or self.username

    @property
    def avatar_url(self):
        if self.avatar:
            return f"https://cdn.discordapp.com/avatars/{self.id}/{self.avatar}.png?size=256"
        return f"https://cdn.discordapp.com/embed/avatars/{int(self.id) % 5}.png"


# Store logged-in users in memory (user_id -> DashboardUser)
_login_users = {}

# Real-time connected clients
_connected_clients = {}

# In-memory log buffer for live log viewer
_log_buffer = []
_log_buffer_lock = threading.Lock()
_MAX_LOG_BUFFER = 5000

# Sync status tracking
_sync_status = {}
_sync_status_lock = threading.Lock()

# Dashboard state cache
_dashboard_cache = {
    'guilds': {},
    'modules': {},
    'settings': {},
    'stats': {},
    'last_update': 0
}
_cache_lock = threading.Lock()

_bot_instance = None
_bot_lock = threading.Lock()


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
            _log_buffer.append({
                'time': datetime.utcnow().isoformat(),
                'level': record.levelname,
                'message': msg,
                'module': record.name
            })
            if len(_log_buffer) > _MAX_LOG_BUFFER:
                _log_buffer.pop(0)
        # Emit to connected clients via SocketIO
        socketio.emit('log_entry', {
            'time': datetime.utcnow().strftime('%H:%M:%S'),
            'level': record.levelname.lower(),
            'message': msg,
            'module': record.name
        }, room='logs')


# Attach log capture to emerald logger
emerald_logger = logging.getLogger("emerald")
emerald_logger.addHandler(LogCapture())


def broadcast_update(event, data, room=None):
    """Broadcast real-time update to connected clients."""
    if room:
        socketio.emit(event, data, room=room)
    else:
        socketio.emit(event, data)


def update_dashboard_cache(key, data):
    """Update dashboard cache and broadcast update."""
    with _cache_lock:
        _dashboard_cache[key] = data
        _dashboard_cache['last_update'] = time.time()
    broadcast_update(f'cache_update_{key}', data)


# ============================================================
# ROUTES
# ============================================================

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
    scope = "identify guilds"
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
        discriminator = user_data.get("discriminator", "0")
        global_name = user_data.get("global_name")
        
        # Create Flask-Login user
        user = DashboardUser(user_id, username, avatar, discriminator, global_name)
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
            "display_name": current_user.display_name,
            "avatar": current_user.avatar_url,
            "discriminator": current_user.discriminator,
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
@login_required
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
                "member_count": g.member_count,
                "owner": str(g.owner_id),
            })
        else:
            # Non-owner: only guilds where user is admin
            member = g.get_member(int(current_user.id))
            if member and member.guild_permissions.administrator:
                guilds.append({
                    "id": str(g.id),
                    "name": g.name,
                    "icon": str(g.icon.url) if g.icon else None,
                    "member_count": g.member_count,
                    "owner": str(g.owner_id),
                })
    
    # Sort by member count descending
    guilds.sort(key=lambda x: x.get('member_count', 0), reverse=True)
    
    return jsonify({"guilds": guilds})


@app.route("/api/guilds/<guild_id>")
@guild_admin_required
def api_guild_detail(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guild = bot.get_guild(int(guild_id))
    if not guild:
        return jsonify({"error": "Guild not found"}), 404
    
    # Get guild settings
    settings = {}
    try:
        import asyncio
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            guild_config = loop.run_until_complete(bot._config.guild_from_id(int(guild_id)).all())
            settings = guild_config
        finally:
            loop.close()
    except Exception:
        pass
    
    return jsonify({
        "id": str(guild.id),
        "name": guild.name,
        "icon": str(guild.icon.url) if guild.icon else None,
        "banner": str(guild.banner.url) if guild.banner else None,
        "owner_id": str(guild.owner_id),
        "member_count": guild.member_count,
        "channels": len(guild.channels),
        "roles": len(guild.roles),
        "emojis": len(guild.emojis),
        "stickers": len(guild.stickers),
        "premium_tier": guild.premium_tier,
        "premium_subscription_count": guild.premium_subscription_count,
        "verification_level": str(guild.verification_level),
        "explicit_content_filter": str(guild.explicit_content_filter),
        "features": guild.features,
        "created_at": guild.created_at.isoformat(),
        "settings": settings,
    })


@app.route("/api/guilds/<guild_id>/modules")
@guild_admin_required
def api_guild_modules(guild_id):
    from emerald.core._cog_manager import ModuleManager, GUILD_MODULES
    try:
        mm = ModuleManager()
        available = set(mm.available_modules())
    except Exception:
        available = set(GUILD_MODULES)
    
    # Get disabled modules for this guild
    bot = _get_bot()
    disabled = set()
    if bot and hasattr(bot, '_disabled_cog_cache'):
        try:
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                disabled = loop.run_until_complete(bot._disabled_cog_cache.get_disabled_in_guild(int(guild_id)))
            finally:
                loop.close()
        except Exception:
            pass
    
    modules = []
    for name in sorted(GUILD_MODULES):
        if name in available:
            is_disabled = name in disabled
            modules.append({
                "name": name,
                "type": "guild",
                "enabled": not is_disabled,
                "can_disable": True,
                "description": _get_module_description(name),
                "settings_url": f"/api/guilds/{guild_id}/modules/{name}/settings",
            })
    
    return jsonify({
        "modules": modules,
        "total": len(modules),
        "enabled": sum(1 for m in modules if m['enabled']),
        "disabled": sum(1 for m in modules if not m['enabled']),
    })


def _get_module_description(name):
    descriptions = {
        "mod": "Core moderation commands (ban, kick, mute, warn, etc.)",
        "modlog": "Moderation logging for all actions",
        "mutes": "Temporary and permanent mute system",
        "warns": "Warning system with auto-actions",
        "filter": "Auto-mod filter for words, links, invites, spam",
        "reports": "User reporting system",
        "tickets": "Support ticket system with transcripts",
        "levels": "XP/Leveling system with role rewards",
        "welcome": "Welcome/Goodbye messages with images",
        "reactionroles": "Reaction roles with buttons/select menus",
        "autorole": "Auto-role assignment on join",
        "economy": "Economy system with currency, shop, jobs",
        "giveaways": "Giveaway management system",
        "starboard": "Starboard for highlighted messages",
        "social": "Twitch/YouTube/Twitter/Reddit notifications",
        "customcom": "Custom commands with variables",
        "tempvoice": "Temporary voice channels",
        "music": "Music playback with Lavalink",
        "stats": "Server statistics and analytics",
        "antiraid": "Anti-raid and anti-nuke protection",
        "permissions": "Custom permissions per command",
        "tags": "Tag system for quick responses",
        "reminders": "Personal and server reminders",
        "polls": "Advanced poll system",
        "suggestions": "Suggestion system with voting",
        "birthdays": "Birthday announcements and roles",
        "afk": "AFK system with nicknames",
        "cleanup": "Message cleanup and purge commands",
        "lockdown": "Channel/server lockdown",
        "voice": "Voice channel management",
        "thread": "Thread management tools",
        "stickers": "Sticker management",
        "emojis": "Custom emoji management",
        "invites": "Invite tracking and management",
        "vanity": "Vanity URL tracking",
    }
    return descriptions.get(name, "No description available")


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
    
    broadcast_update('module_toggled', {
        'guild_id': guild_id,
        'module': module_name,
        'enabled': enabled
    }, room=f'guild_{guild_id}')
    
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
                    settings = {k: v for k, v in guild_config.items()}
                finally:
                    loop.close()
            except Exception:
                pass
    
    # Get settings schema if available
    schema = _get_module_settings_schema(module_name)
    
    return jsonify({
        "module": module_name,
        "settings": settings,
        "schema": schema,
        "guild_id": guild_id,
    })


def _get_module_settings_schema(module_name):
    """Return JSON schema for module settings."""
    schemas = {
        "welcome": {
            "type": "object",
            "properties": {
                "enabled": {"type": "boolean", "default": False},
                "channel": {"type": "string", "format": "channel"},
                "message": {"type": "string", "default": "Welcome {user} to {server}!"},
                "embed_enabled": {"type": "boolean", "default": True},
                "embed_title": {"type": "string", "default": "Welcome!"},
                "embed_description": {"type": "string"},
                "embed_color": {"type": "string", "format": "color", "default": "#50C878"},
                "embed_thumbnail": {"type": "boolean", "default": True},
                "embed_image": {"type": "string", "format": "url"},
                "dm_enabled": {"type": "boolean", "default": False},
                "dm_message": {"type": "string"},
            }
        },
        "levels": {
            "type": "object",
            "properties": {
                "enabled": {"type": "boolean", "default": False},
                "xp_per_message": {"type": "integer", "default": 15, "minimum": 1, "maximum": 100},
                "xp_cooldown": {"type": "integer", "default": 60, "minimum": 10},
                "voice_xp_per_minute": {"type": "integer", "default": 10, "minimum": 1},
                "level_up_channel": {"type": "string", "format": "channel"},
                "level_up_message": {"type": "string", "default": "Congrats {user}, you reached level {level}!"},
                "role_rewards": {"type": "array", "items": {"type": "object", "properties": {
                    "level": {"type": "integer"},
                    "role": {"type": "string", "format": "role"},
                }}},
                "stack_rewards": {"type": "boolean", "default": False},
            }
        },
        "reactionroles": {
            "type": "object",
            "properties": {
                "panels": {"type": "array", "items": {"type": "object", "properties": {
                    "name": {"type": "string"},
                    "channel": {"type": "string", "format": "channel"},
                    "message_id": {"type": "string"},
                    "type": {"type": "string", "enum": ["button", "select", "reaction"]},
                    "roles": {"type": "array", "items": {"type": "object", "properties": {
                        "role": {"type": "string", "format": "role"},
                        "label": {"type": "string"},
                        "emoji": {"type": "string"},
                        "description": {"type": "string"},
                    }}},
                }}},
            }
        },
    }
    return schemas.get(module_name, {})


@app.route("/api/guilds/<guild_id>/modules/<module_name>/settings", methods=["POST"])
@guild_admin_required
def api_update_module_settings(guild_id, module_name):
    data = request.get_json() or {}
    bot = _get_bot()
    
    if bot:
        cog = bot.get_cog(module_name)
        if cog and hasattr(cog, 'config'):
            try:
                import asyncio
                loop = asyncio.new_event_loop()
                asyncio.set_event_loop(loop)
                try:
                    guild_obj = bot.get_guild(int(guild_id))
                    for key, value in data.items():
                        loop.run_until_complete(cog.config.guild(guild_obj).set_raw(key, value=value))
                finally:
                    loop.close()
            except Exception as e:
                return jsonify({"error": str(e)}), 500
    
    broadcast_update('settings_updated', {
        'guild_id': guild_id,
        'module': module_name,
        'settings': data
    }, room=f'guild_{guild_id}')
    
    return jsonify({
        "module": module_name,
        "settings": data,
        "guild_id": guild_id,
        "updated": True,
    })


@app.route("/api/guilds/<guild_id>/channels")
@guild_admin_required
def api_guild_channels(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guild = bot.get_guild(int(guild_id))
    if not guild:
        return jsonify({"error": "Guild not found"}), 404
    
    channels = []
    for ch in guild.channels:
        channels.append({
            "id": str(ch.id),
            "name": ch.name,
            "type": str(ch.type),
            "position": ch.position,
            "category_id": str(ch.category_id) if ch.category_id else None,
            "nsfw": getattr(ch, 'nsfw', False),
        })
    
    return jsonify({"channels": channels})


@app.route("/api/guilds/<guild_id>/roles")
@guild_admin_required
def api_guild_roles(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guild = bot.get_guild(int(guild_id))
    if not guild:
        return jsonify({"error": "Guild not found"}), 404
    
    roles = []
    for role in guild.roles:
        if role.is_default():
            continue
        roles.append({
            "id": str(role.id),
            "name": role.name,
            "color": f"#{role.color.value:06x}",
            "position": role.position,
            "permissions": role.permissions.value,
            "mentionable": role.mentionable,
            "hoist": role.hoist,
            "managed": role.managed,
            "member_count": len(role.members),
        })
    
    roles.sort(key=lambda x: x['position'], reverse=True)
    return jsonify({"roles": roles})


@app.route("/api/guilds/<guild_id>/members")
@guild_admin_required
def api_guild_members(guild_id):
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guild = bot.get_guild(int(guild_id))
    if not guild:
        return jsonify({"error": "Guild not found"}), 404
    
    members = []
    for member in guild.members:
        if member.bot:
            continue
        members.append({
            "id": str(member.id),
            "name": member.name,
            "display_name": member.display_name,
            "avatar": str(member.display_avatar.url),
            "joined_at": member.joined_at.isoformat() if member.joined_at else None,
            "roles": [str(r.id) for r in member.roles if not r.is_default()],
            "top_role": str(member.top_role.id) if member.top_role else None,
            "bot": member.bot,
        })
    
    return jsonify({"members": members, "total": len(members)})


# Admin routes
@app.route("/api/admin/status")
@owner_required
def api_admin_status():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    guilds = [{"id": str(g.id), "name": g.name, "icon": str(g.icon.url) if g.icon else None, "member_count": g.member_count} for g in bot.guilds]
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
        try:
            import asyncio
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            try:
                bot_name = loop.run_until_complete(bot._config.bot_name())
                activity_type = loop.run_until_complete(bot._config.activity_type())
                activity_name = loop.run_until_complete(bot._config.activity_name())
                color_primary = loop.run_until_complete(bot._config.bot_color_primary())
                color_secondary = loop.run_until_complete(bot._config.bot_color_secondary())
                bot_icon = loop.run_until_complete(bot._config.bot_icon())
            finally:
                loop.close()
        except Exception:
            bot_name = "Emerald Bot"
            activity_type = "playing"
            activity_name = "Emerald Bot"
            color_primary = "#50C878"
            color_secondary = "#2E8B57"
            bot_icon = "/static/emerald.png"
        
        return jsonify({
            "bot_name": bot_name,
            "activity_type": activity_type,
            "activity_name": activity_name,
            "bot_color_primary": color_primary,
            "bot_color_secondary": color_secondary,
            "bot_icon": bot_icon,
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
            if "bot_icon" in data:
                loop.run_until_complete(bot._config.bot_icon.set(data["bot_icon"]))
        finally:
            loop.close()
        
        broadcast_update('appearance_updated', data)
        return jsonify({"updated": True, "settings": data})


@app.route("/api/admin/invite")
@owner_required
def api_admin_invite():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    import discord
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
        "logs": logs[-200:],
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
    
    from emerald.core._i18n import SUPPORTED_LOCALES
    return jsonify({
        "guild_id": guild_id,
        "current_locale": current_locale,
        "available_locales": [
            {"code": code, "name": name}
            for code, name in SUPPORTED_LOCALES.items()
        ]
    })


@app.route("/api/modules/dependencies")
@login_required
def api_module_dependencies():
    from emerald.core._cog_manager import GUILD_MODULES
    dependencies = {
        "modlog": ["mod"],
        "mutes": ["mod"],
        "warns": ["mod"],
        "filter": ["mod"],
        "reports": ["mod"],
        "tickets": ["mod"],
        "levels": [],
        "welcome": [],
        "reactionroles": [],
        "autorole": [],
        "economy": [],
        "giveaways": [],
        "starboard": [],
        "social": [],
        "customcom": [],
        "tempvoice": [],
        "music": [],
        "stats": [],
        "antiraid": [],
        "permissions": [],
        "tags": [],
        "reminders": [],
        "polls": [],
        "suggestions": [],
        "birthdays": [],
        "afk": [],
        "cleanup": ["mod"],
        "lockdown": ["mod"],
        "voice": [],
        "thread": [],
        "stickers": [],
        "emojis": [],
        "invites": [],
        "vanity": [],
    }
    return jsonify({
        "dependencies": dependencies,
        "modules": list(GUILD_MODULES),
    })


# SocketIO events
@socketio.on('connect')
def handle_connect():
    client_id = request.sid
    _connected_clients[client_id] = {
        'user_id': current_user.id if current_user.is_authenticated else None,
        'connected_at': datetime.utcnow().isoformat(),
    }
    log.info(f"Client connected: {client_id}")


@socketio.on('disconnect')
def handle_disconnect():
    client_id = request.sid
    _connected_clients.pop(client_id, None)
    log.info(f"Client disconnected: {client_id}")


@socketio.on('join_guild')
def handle_join_guild(data):
    guild_id = data.get('guild_id')
    if guild_id:
        join_room(f'guild_{guild_id}')
        emit('joined_guild', {'guild_id': guild_id})


@socketio.on('leave_guild')
def handle_leave_guild(data):
    guild_id = data.get('guild_id')
    if guild_id:
        leave_room(f'guild_{guild_id}')


@socketio.on('join_logs')
def handle_join_logs():
    join_room('logs')
    # Send recent logs
    with _log_buffer_lock:
        recent = _log_buffer[-100:]
    emit('log_history', recent)


@socketio.on('request_stats')
def handle_request_stats():
    bot = _get_bot()
    if bot:
        emit('stats_update', {
            'guilds': len(bot.guilds),
            'users': len(set(m for g in bot.guilds for m in g.members)),
            'latency': round(bot.latency * 1000) if bot.latency else 0,
            'uptime': str(datetime.utcnow() - bot._uptime) if hasattr(bot, '_uptime') and bot._uptime else None,
        })


def run_dashboard():
    log.info("Starting Emerald Dashboard on 0.0.0.0:%s", DASH_PORT)
    try:
        socketio.run(app, host="0.0.0.0", port=DASH_PORT, debug=False, use_reloader=False, allow_unsafe_werkzeug=True)
    except Exception as e:
        log.error("Dashboard error: %s", e)


def start_dashboard_thread():
    t = threading.Thread(target=run_dashboard, daemon=True, name="emerald-dashboard")
    t.start()
    log.info("Dashboard thread started.")
    return t