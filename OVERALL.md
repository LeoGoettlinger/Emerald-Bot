# Emerald Bot - OVERALL Documentation

## 📋 Inhaltsverzeichnis
1. [Was ist Emerald Bot?](#was-ist-emerald-bot)
2. [Architektur Übersicht](#architektur-übersicht)
3. [Core System](#core-system)
4. [Modul-System](#modul-system)
5. [Dashboard](#dashboard)
6. [Owner-Tools](#owner-tools)
7. [Guild-Admin-Tools](#guild-admin-tools)
8. [Konfiguration](#konfiguration)
9. [Deployment](#deployment)
10. [Wie es funktioniert](#wie-es-funktioniert)

---

## Was ist Emerald Bot?

**Emerald Bot** ist ein vollständig selbstständiger, multifunktionaler Discord-Bot, der aus dem **Red-DiscordBot**-Framework transformiert wurde. Er bietet:

- **31 eingebaute Module** für Moderation, Spaß, Utility, Wirtschaft und mehr
- **Slash-Only-Befehle** in Guilds (keine Prefix-Befehle)
- **DM-Admin-Zugang** für den Bot-Owner
- **Web-Dashboard** mit OAuth2-Login und vollständiger Verwaltung
- **Per-Guild-Einstellungen** für Module, Sprache und Konfiguration
- **Automatische Speicherung** aller Einstellungen

### Basis
- **Framework**: Red-DiscordBot v3.5.25.dev1 (transformiert)
- **Python**: 3.11+
- **discord.py**: 2.7.1
- **Lizenz**: GPLv3

---

## Architektur Übersicht

```
emerald-bot/
├── emerald/                    # Hauptpaket (umbenannt von redbot/)
│   ├── core/                   # Kern-System
│   │   ├── bot.py              # Emerald Bot Klasse
│   │   ├── core_commands.py    # Core-Befehle (setbot, slash, etc.)
│   │   ├── _cli.py             # CLI-Interface
│   │   ├── _cog_manager.py     # Modul-Manager
│   │   ├── _events.py          # Event-Handler (on_ready, etc.)
│   │   ├── _global_checks.py   # Globale Berechtigungsprüfungen
│   │   ├── app_commands/       # Slash-Command-System
│   │   ├── commands/           # Präfix-Command-System
│   │   ├── config/             # Konfigurations-System
│   │   ├── data_manager.py     # Datenpfad-Verwaltung
│   │   ├── i18n.py             # Internationalisierung
│   │   └── ...
│   ├── modules/                # 31 eingebaute Module
│   │   ├── admin/
│   │   ├── mod/
│   │   ├── fun/
│   │   ├── ...
│   │   └── guildmodules/       # Guild-Modul-Verwaltung (Slash)
│   ├── dashboard/              # Flask Web-UI
│   │   ├── app.py              # API-Endpunkte
│   │   ├── templates/
│   │   └── static/
│   ├── locales/                # Übersetzungen (de-DE default)
│   ├── vendored/               # Discord-Ext-Menus
│   ├── cogs/                   # Kompatibilitäts-Layer
│   └── __main__.py             # CLI-Einstiegspunkt
├── sources/                    # Original-Quellrepos (unverändert)
├── main.py                     # Pterodactyl-Einstiegspunkt
├── requirements.txt
├── pyproject.toml
├── .env.example
└── docs/
```

---

## Core System

### Emerald Bot Klasse (`core/bot.py`)

Die `Emerald`-Klasse erweitert `Red` und ist das Herz des Bots:

**Wichtigste Features:**
- **Slash-Only in Guilds**: Präfix-Befehle sind in Guilds deaktiviert
- **DM-Admin**: Nur der Owner kann Präfix-Befehle in DMs nutzen
- **Per-Guild-Module**: Module können pro Guild ein-/ausgeschaltet werden
- **Automatische Aktivität**: Bot-Aktivität wird aus Config geladen und auf Startup gesetzt
- **RPC-frei**: Kein RPC-Server für geringeren Ressourcenverbrauch

**Berechtigungs-Checks:**
```python
# 1. Slash-Only in Guilds
if ctx.guild is not None and ctx.interaction is None:
    return False  # Blockiert Präfix-Befehle in Guilds

# 2. DM-Admin Only
if ctx.guild is None and ctx.interaction is None:
    return await ctx.bot.is_owner(ctx.author)  # Nur Owner in DMs

# 3. Modul aktiv in Guild
if ctx.guild is not None:
    return not await ctx.bot._disabled_cog_cache.cog_disabled_in_guild(
        module_name, ctx.guild.id
    )
```

### CLI-System (`core/_cli.py`)

Der `emerald`-Befehl ist der Einstiegspunkt:

```bash
emerald <instance_name> [arguments]

# Wichtige Flags:
--no-prompt              # Keine interaktive Konfiguration
--token TOKEN            # Discord-Bot-Token
--owner OWNER_ID         # Discord-User-ID des Owners
--prefix PREFIX          # Präfix für DM-Befehle (Standard: !)
--rpc                    # RPC-Server aktivieren
--dry-run                # Bot nach Config-Check beenden
```

**Neue Flags:**
- `--global-admin-id` (entfernt, Owner ist jetzt einziger Admin)
- Automatische Instanz-Erstellung in `main.py`

### Event-System (`core/_events.py`)

**on_ready Event:**
1. Bot erscheint online
2. Lädt gespeicherte Aktivität (`_apply_bot_appearance`)
3. Sendet Startup-DM an Owner mit verfügbaren DM-Befehlen
4. Startet Dashboard-Thread
5. Setzt `_red_ready` Flag

---

## Modul-System

### Überblick

**31 Module** sind verfügbar, aufgeteilt in:

#### Guild Modules (alle 31)
Alle Module sind **Guild Modules** - sie können pro Guild ein-/ausgeschaltet werden:

| Modul | Beschreibung |
|-------|-------------|
| `admin` | Server-Verwaltung, Announcements |
| `alias` | Alias-System für Befehle |
| `aliases` | Erweitertes Alias-System |
| `audio` | Musik-Player (Lavalink) |
| `calculator` | Taschenrechner |
| `cleanup` | Nachrichten bereinigen |
| `customcom` | Benutzerdefinierte Befehle |
| `downloader` | Modul-Installation (Repo-add) |
| `economy` | Wirtschaftssystem (Bank) |
| `filter` | Wort-Filter |
| `fun` | Spaß-Befehle (8ball, etc.) |
| `general` | Allgemeine Befehle (ping, serverinfo) |
| `image` | Bild-Manipulation |
| `linkquoter` | Link-Zitate |
| `misc` | Verschiedene Befehle |
| `mod` | Moderations-Befehle (kick, ban, etc.) |
| `modlog` | Mod-Log |
| `mutes` | Mute-System |
| `permissions` | Berechtigungs-Management |
| `reacttocommand` | Reaktionen zu Befehlen |
| `reminders` | Erinnerungen |
| `reports` | User-Reports |
| `serverstats` | Server-Statistiken |
| `starboard` | Starboard |
| `streams` | Stream-Benachrichtigungen |
| `tags` | Tag-System |
| `tickets` | Ticket-System |
| `translate` | Übersetzung |
| `trivia` | Quiz-Spiel |
| `uptime` | Uptime-Monitoring |
| `warnings` | Warn-System |

### Modul-Verwaltung

**Standard-Verhalten:**
- Neue Guilds starten mit **keinen aktivierten Modulen** (clean slate)
- Der Owner kann Module global aktivieren
- Guild-Admins können Module in ihrer Guild aktivieren/deaktivieren
- Einstellungen werden pro Guild gespeichert

**Modul-Pfade:**
```
emerald/modules/           # Eingebaute Module (31)
emerald/cogs/              # Kompatibilitäts-Layer (aus sources/)
sources/                   # Original-Repos (unverändert)
```

### Modul-Abhängigkeiten

```python
MODULE_DEPENDENCIES = {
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
```

Wenn ein Modul aktiviert wird, werden seine Abhängigkeiten automatisch aktiviert.

---

## Dashboard

### Überblick

Das Dashboard ist eine **Flask-Webanwendung**, die in einem separaten Thread läuft:

- **Bind**: `0.0.0.0:$DASH_PORT` (Standard: 2504)
**Theme**: Emerald Grün (#50C878)
- **OAuth2**: Discord-Login für sichere Authentifizierung

### Öffentliche Endpunkte

| Endpunkt | Methode | Beschreibung |
|----------|---------|--------------|
| `/` | GET | Dashboard-UI |
| `/health` | GET | Gesundheits-Check (JSON) |
| `/health/detailed` | GET | Detaillierter Status (CPU, RAM, Module) |
| `/login` | GET | Discord OAuth2-Login |
| `/oauth/callback` | GET | OAuth2-Callback |
| `/api/auth/check` | GET | Authentifizierungs-Status |
| `/api/auth/logout` | POST | Logout |

### Guild-Modul-Management

| Endpunkt | Methode | Beschreibung |
|----------|---------|--------------|
| `/api/guilds` | GET | Liste aller Guilds |
| `/api/guilds/<id>/modules` | GET | Module einer Guild |
| `/api/guilds/<id>/modules/<name>` | POST | Modul togglen |
| `/api/guilds/<id>/modules/<name>/settings` | GET/POST | Modul-Einstellungen |
| `/api/guilds/<id>/locales` | GET/POST | Sprache einer Guild |
| `/api/guilds/<id>/locale` | GET/POST | Sprache setzen |

### Owner-Admin-Panel

| Endpunkt | Methode | Beschreibung |
|----------|---------|--------------|
| `/api/admin/status` | GET | Bot-Status (Guilds, Users, Latency) |
| `/api/admin/shutdown` | POST | Bot herunterfahren |
| `/api/admin/restart` | POST | Bot neustarten |
| `/api/admin/sync` | POST | Slash-Commands synchronisieren |
| `/api/admin/sync/status` | GET | Letzter Sync-Status |
| `/api/admin/appearance` | GET/POST | Bot-Erscheinung (Name, Farben, Aktivität) |
| `/api/admin/invite` | GET | Invite-Link-Generator |
| `/api/admin/logs` | GET | Live-Logs (letzte 100 Einträge) |
| `/api/admin/locales` | GET | Verfügbare Sprachen |
| `/api/modules/dependencies` | GET | Modul-Abhängigkeiten |

### Dashboard-Features

**Öffentlich (Guild-Mitglieder):**
- **Guild-Module**: Alle 31 Module anzeigen, togglen per Guild
- **Guild-Selector**: dropdown um Guild zu wechseln
- **Modul-Toggles**: Ein/Aus-Schalter für jedes Modul

**Owner-Only (Admin-Panel):**
- **Bot Control**: Shutdown, Restart, Slash-Sync
- **Appearance Editor**: Name, Primär-/Sekundärfarbe, Aktivitätstyp, Aktivitätsname
- **Invite Generator**: OAuth2-URL mit `bot` + `applications.commands` Scopes
- **Live Log Viewer**: Auto-Refresh alle 5 Sekunden
- **Health Check**: Memory (RSS/VMS), CPU %, Latency, Uptime
- **Sync Status**: Letzter Sync-Zeitpunkt, Anzahl synchronisierter Befehle

---

## Owner-Tools

### DM-Befehle (Präfix: `!`)

Nur der **Owner** kann diese Befehle in DMs nutzen:

**Bot-Erscheinung:**
```bash
!setbot name <name>              # Bot-Namen setzen (max. 32 Zeichen)
!setbot activity <typ> <name>    # Aktivität setzen (playing/streaming/listening/watching/competing/custom)
!setbot colors <primary> <secondary>  # Farben setzen (Hex: #50C878)
!setbot icon <pfad>              # Icon-Pfad setzen
!setbot reset                    # Auf Standard zurücksetzen
```

**Bot-Steuerung:**
```bash
!shutdown [silently]             # Bot herunterfahren
!restart [silently]              # Bot neustarten
!slash sync [guild]              # Slash-Commands synchronisieren
```

**Modul-Verwaltung:**
```bash
!slash enable <command> <type>   # Slash-Command aktivieren
!slash disable <command> <type>  # Slash-Command deaktivieren
!slash list                      # Alle Slash-Commands auflisten
!slash enablecog <cog_names...>  # Alle Commands eines Moduls aktivieren
!slash disablecog <cog_names...> # Alle Commands eines Moduls deaktivieren
```

### Dashboard-Admin-Panel

Alle Owner-Befehle sind auch im Dashboard verfügbar:
- **Bot Control**: Shutdown, Restart, Sync-Buttons
- **Appearance Editor**: Formular für Name, Farben, Aktivität
- **Invite Generator**: Auto-generierter OAuth2-Link
- **Live Logs**: Echtzeit-Log-Viewer
- **Health Check**: System-Ressourcen

**Alle Änderungen werden automatisch gespeichert** und bleiben nach einem Neustart erhalten.

---

## Guild-Admin-Tools

### Slash-Befehle

Guild-Admins können Module in ihrer Guild verwalten:

```bash
/guildmodules enable <module>    # Modul aktivieren
/guildmodules disable <module>   # Modul deaktivieren
/guildmodules list               # Alle Module und Status auflisten
```

### Dashboard

Guild-Admins können über das Dashboard:
- **Guild auswählen** (Dropdown)
- **Module togglen** (Ein/Aus-Schalter)
- **Einstellungen** pro Modul anzeigen/bearbeiten (geplant)
- **Sprache** der Guild ändern

### Berechtigungen

- **Owner**: Volle Kontrolle über alle Guilds, global
- **Guild-Admin**: Kann Module in seiner Guild verwalten
- **Mitglieder**: Keine Modul-Verwaltung

---

## Konfiguration

### Umgebungsvariablen (`.env`)

```env
TOKEN=your_bot_token_here
OWNER_ID=123456789012345678
CLIENT_ID=1234567890123456789
DASH_CLIENT_ID=1234567890123456789
DASH_CLIENT_SECRET=your_dash_client_secret
DASH_PORT=2504
```

### Konfigurations-Hierarchie

1. **Global** (alle Guilds):
   - Bot-Erscheinung (Name, Farben, Aktivität)
   - Standard-Module (System Modules)
   - Globale Einstellungen

2. **Per Guild**:
   - Aktivierte/deaktivierte Module
   - Modul-Einstellungen
   - Sprache/Locale
   - Präfix (für DM-Befehle)

3. **Per User**:
   - Embed-Einstellungen

### Speicherorte

```
/home/container/
├── .env                        # Umgebungsvariablen
├── emerald_data/               # Bot-Daten
│   ├── core/                   # Core-Konfiguration
│   ├── cogs/                   # Modul-Daten
│   └── logs/                   # Log-Dateien
└── .local/                     # Lokale Installation
```

---

## Deployment

### Lokal

```bash
# 1. Virtual Environment erstellen
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 2. Abhängigkeiten installieren
pip install -r requirements.txt

# 3. .env konfigurieren
cp .env.example .env
# .env bearbeiten mit Token, Owner ID, etc.

# 4. Instanz erstellen
emerald-setup

# 5. Bot starten
python main.py
```

### Pterodactyl

Siehe `PTERODACTYL.md` für detaillierte Anleitung.

**Voraussetzungen:**
- Python 3.11
- 500 MB RAM
- Node.js 18+ (für Dashboard)

**Start-Befehl:**
```bash
python main.py
```

**Umgebungsvariablen in Pterodactyl:**
- `TOKEN`: Discord-Bot-Token
- `OWNER_ID`: Discord-User-ID des Owners
- `DASH_CLIENT_ID`: Discord-OAuth2-Client-ID
- `DASH_CLIENT_SECRET`: Discord-OAuth2-Client-Secret
- `DASH_PORT`: Dashboard-Port (Standard: 2504)

---

## Wie es funktioniert

### Startup-Sequenz

```
1. main.py lädt .env
2. Erstellt Emerald-Instanz falls nötig
3. Startet Dashboard-Thread (nach 30s Verzögerung)
4. Ruft emerald CLI auf
5. CLI parst Argumente
6. Bot lädt basic_config
7. Bot verbindet zu Discord
8. on_ready Event:
   - Lädt Bot-Erscheinung aus Config
   - Sendet Startup-DM an Owner
   - Setzt _red_ready Flag
9. _pre_connect:
   - Lädt Core-Module (admin, general, mod, etc.)
   - Initialisiert Modlog, Bank
   - Lädt alle verfügbaren Module
10. setup_hook:
    - Setzt Owner-Berechtigungen
    - Ruft _pre_connect auf
```

### Slash-Command-Registrierung

```
1. Bot lädt Module
2. Jedes Modul registriert seine Slash-Commands
3. Bot.tree sammelt alle Commands
4. !slash sync oder /sync:
   - Synchronisiert mit Discord API
   - Commands erscheinen in Discord
```

### Per-Guild-Modul-System

```
1. Bot startet
2. Lädt alle Module (31 Stück)
3. Prüft pro Guild:
   - Ist Modul in disabled_cog_cache?
   - Nein → Modul ist aktiv
   - Ja → Modul ist deaktiviert
4. Bei Modul-Aktivierung:
   - Cache.default_enable(module_name)
   - Modul wird in allen Guilds aktiviert
5. Bei Modul-Deaktivierung:
   - Cache.default_disable(module_name)
   - Modul wird in allen Guilds deaktiviert
6. Guild-spezifische Deaktivierung:
   - Cache.disable_cog_in_guild(module_name, guild_id)
   - Nur in dieser Guild deaktiviert
```

### Dashboard-Architektur

```
Flask-App (Thread)
├── Static Files (CSS, JS, Bilder)
├── Templates (HTML)
└── API-Endpunkte:
    ├── /api/guilds/*          # Guild-Daten
    ├── /api/admin/*           # Owner-Funktionen
    ├── /api/auth/*            # OAuth2-Authentifizierung
    └── /api/modules/*         # Modul-Management
```

**Bot-Referenz:**
- `set_bot(bot)` wird in `on_ready` aufgerufen
- Dashboard speichert Referenz in `_bot_instance`
- Alle API-Endpunkte greifen auf `_get_bot()` zu

### OAuth2-Flow

```
1. User klickt "Login" auf Dashboard
2. Redirect zu Discord OAuth2:
   https://discord.com/api/oauth2/authorize?
     client_id=DASH_CLIENT_ID
     &redirect_uri=http://localhost:2504/oauth/callback
     &response_type=code
     &scope=identify
3. User autorisiert
4. Discord redirectet mit ?code=...
5. Dashboard tauscht code gegen access_token
6. Ruft /users/@me auf
7. Speichert User in Session
8. Prüft ob User Owner ist
9. Zeigt Admin-Panel wenn Owner
```

### Aktivitäts-System

```python
# Config keys:
activity_type = "playing" | "streaming" | "listening" | "watching" | "competing" | "custom"
activity_name = "Emerald Bot"

# Startup:
async def _apply_bot_appearance(bot):
    activity_type = await bot._config.activity_type()
    activity_name = await bot._config.activity_name()
    
    type_map = {
        "playing": discord.ActivityType.playing,
        "streaming": discord.ActivityType.streaming,
        # ...
    }
    
    activity = discord.Activity(name=activity_name, type=atype)
    await bot.change_presence(activity=activity)
```

---

## Sicherheit

### Berechtigungen

| Aktion | Erforderliche Berechtigung |
|--------|---------------------------|
| DM-Befehle nutzen | Bot-Owner |
| Slash-Commands in Guild | Guild-Administrator |
| Module verwalten (Guild) | Guild-Administrator |
| Bot herunterfahren | Bot-Owner |
| Bot-Erscheinung ändern | Bot-Owner |
| Dashboard Admin-Panel | Bot-Owner (via OAuth2) |

### Einschränkungen

- **Keine Prefix-Befehle in Guilds**: Verhindert Spam und Missbrauch
- **DM-Admin only**: Nur Owner kann Präfix-Befehle nutzen
- **Slash-Only**: Alle Guild-Befehle sind Slash-Commands
- **OAuth2**: Dashboard-Login nur für verifizierte Discord-User

---

## Performance

### Optimierungen

- **JSON-Treiber**: Standard-Speicher (keine DB)
- **Lazy Loading**: Module werden nur geladen wenn aktiviert
- **Kein RPC**: RPC-Server standardmäßig deaktiviert
- **Ein effizienter Slash-Tree-Sync**: Einmaliger Sync beim Start
- **Memory Target**: <500 MB im Leerlauf

### Ressourcen-Nutzung

```
Leerlauf (keine Guilds):
- RAM: ~200 MB
- CPU: <1%

Mit 10 Guilds, alle Module aktiv:
- RAM: ~300-400 MB
- CPU: 1-2%
```

---

## Entwickler-Informationen

### Modul erstellen

```python
# emerald/modules/meinmodul/__init__.py
from emerald.core import commands, Config

class MeinModul(commands.Cog):
    """Mein benutzerdefiniertes Modul."""
    
    def __init__(self, bot):
        self.bot = bot
        self.config = Config.get_conf(self, 1234567890)
    
    @commands.command()
    async def hallo(self, ctx):
        """Sagt Hallo."""
        await ctx.send("Hallo!")

def setup(bot):
    bot.add_cog(MeinModul(bot))
```

### Dashboard erweitern

```python
# In emerald/dashboard/app.py

@app.route("/api/custom-endpoint")
def custom_endpoint():
    bot = _get_bot()
    if bot is None:
        return jsonify({"error": "Bot not ready"}), 503
    
    # Deine Logik hier
    return jsonify({"result": "success"})
```

### Tests ausführen

```bash
# Bot starten (dry-run)
python -c "
import sys
sys.argv = ['emerald', 'emerald', '--no-prompt', '--token', 'fake', '--prefix', '!', '--owner', '123']
from emerald.__main__ import main
main()
"

# Dashboard testen
python -c "
from emerald.dashboard.app import app
client = app.test_client()
print(client.get('/').status_code)
print(client.get('/health').status_code)
"

# Module auflisten
python -c "
import asyncio
from emerald.core._cog_manager import ModuleManager

async def main():
    mm = ModuleManager()
    mods = await mm.available_modules()
    print(f'Total: {len(mods)}')
    for m in sorted(mods): print(f'  {m}')

asyncio.run(main())
"
```

---

## Bekannte Einschränkungen

1. **AAA3A_utils**: Patched für Emerald-Imports, aber Upstream-Änderungen könnten brechen
2. **discord.py Version**: 2.7.1 required für `AppInstallationType` etc.
3. **Downloader**: Vorhanden aber repo-add/cog-install absichtlich deaktiviert (R3)
4. **Dashboard OAuth**: Benötigt `DASH_CLIENT_ID` und `DASH_CLIENT_SECRET` in `.env`
5. **Memory**: Getestet ~200-300MB im Leerlauf, mit allen Modulen ~400MB

---

## Support & Links

- **Dokumentation**: https://docs.emerald.bot
- **GitHub**: https://github.com/Emerald-Bot-Team/emerald-bot
- **Discord**: (invite link)
- **Issues**: https://github.com/Emerald-Bot-Team/emerald-bot/issues

---

## Credits

Basierend auf **Red-DiscordBot** von Cog-Creators unter GPLv3.
Zusätzliche Module von:
- TrustyJAID/Trusty-cogs
- phenom4n4n/phen-cogs
- AAA3A-AAA3A/AAA3A-cogs
- Vexed01/Vex-Cogs

Siehe `CREDITS.md` für vollständige Attribution.

---

*Erstellt am: 2026-08-28*  
*Version: 3.5.0*  
*Bot-Name: Emerald Bot*  
*Theme: Emerald Grün (#50C878)*
