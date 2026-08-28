# Emerald Bot - OVERALL Documentation

**Version:** 3.5.0  
**Datum:** 2026-08-28  
**Lizenz:** GPLv3  
**Basis:** Red-DiscordBot v3.5.25.dev1 (transformiert)

---

## 📋 Inhaltsverzeichnis

1. [Was ist Emerald Bot?](#was-ist-emerald-bot)
2. [Komplettes Modul-Verzeichnis](#komplettes-modul-verzeichnis)
3. [Architektur Übersicht](#architektur-übersicht)
4. [Core System](#core-system)
5. [Modul-System](#modul-system)
6. [Dashboard](#dashboard)
7. [Owner-Tools](#owner-tools)
8. [Guild-Admin-Tools](#guild-admin-tools)
9. [Komplettes Kommando-Verzeichnis](#komplettes-kommando-verzeichnis)
10. [Konfiguration](#konfiguration)
11. [Deployment](#deployment)
12. [Wie es funktioniert](#wie-es-funktioniert)
13. [Performance](#performance)
14. [Sicherheit](#sicherheit)
15. [Datei-Struktur](#datei-struktur)
16. [API-Referenz](#api-referenz)
17. [Troubleshooting](#troubleshooting)

---

## Was ist Emerald Bot?

**Emerald Bot** ist ein vollständig selbstständiger, multifunktionaler Discord-Bot, der aus dem **Red-DiscordBot**-Framework transformiert wurde. Er bietet:

- **55 ULTIMATE Module** mit **200+ Features** aus 203 Source-Cogs
- **Slash-Only-Befehle** in Guilds (keine Prefix-Befehle)
- **DM-Admin-Zugang** für den Bot-Owner
- **Web-Dashboard** mit OAuth2-Login und vollständiger Verwaltung
- **Per-Guild-Einstellungen** für Module, Sprache und Konfiguration
- **Automatische Speicherung** aller Einstellungen
- **Merging-System** das doppelte Cogs zu besseren Modulen kombiniert

### Basis
- **Framework**: Red-DiscordBot v3.5.25.dev1 (transformiert)
- **Python**: 3.11+ (getestet mit 3.12)
- **discord.py**: 2.7.1
- **Lizenz**: GPLv3
- **Theme**: Emerald Grün (#50C878 / #2E8B57)

### Ursprungs-Cogs
| Repo | Cogs | Beschreibung |
|------|------|-------------|
| aaa3a-cogs | 80 | AAA3A's cogs (Spiele, Utility, Security) |
| trusty-cogs | 47 | TrustyJAID's cogs (Fun, Media, Server) |
| phen-cogs | 26 | phenom4n4n's cogs (Utility, Tags) |
| vex-cogs | 25 | Vexed01's cogs (Utility, Fun) |
| Red core | 25 | Red-DiscordBot Kern-Module |
| **TOTAL** | **203** | **Alle in 55 ULTIMATE Module gemerged** |

---

## Komplettes Modul-Verzeichnis

### Alle 55 ULTIMATE Module

| # | Modul | Beschreibung | Source Cogs | Features |
|---|-------|-------------|-------------|----------|
| 1 | `moderation` | Ban, Kick, Mute, Warn, Filter, AutoMod, ModLog, Reports | 15 | ban, kick, mute, warn, filter, automod, modlog, report, antinuke, security, simplesanction, onlyallow, cmdlog, caseinsensitive, banchart, antihonde |
| 2 | `server_management` | Server-Konfiguration, Aliases, Custom Commands, Permissions, Cleanup, Roles | 17 | admin, alias, customcom, permissions, cleanup, roletools, rolesbuttons, cmdchannel, clearchannel, transferchannel, viewpermissions, memberprefix, prefix, roleutils, permissionslocker, onlyallow, inviteblocklist |
| 3 | `entertainment` | Spiele, Wirtschaft, Rechner, Trivia, Fun | 27 | fun, trivia, economy, calculator, botsaysgame, fastclickgame, guessthecandygame, memorygame, blackteagame, acronymgame, wordlegame, rolloutgame, russianroulettegame, splitorstealgame, mafiagame, connect4, plaguegame, typeracer, ratings, petpet, bingo, cah, crabrave, destiny, elements, hockey, tarot, roleplay |
| 4 | `utility` | Allgemeine Befehle, Erinnerungen, Übersetzung, Wetter, Zeit, Tools | 30 | general, misc, reminders, translate, weather, timechannel, conversions, encoding, timestamp, customping, disboardreminder, mentionprefix, getloc, dictionary, recipes, passwordsgenerator, lintcodes, getdocs, gistshandler, codesnippets, ctxvar, embedutils, editfile, exportchannel, consolelogs, autotraceback, ctrlz, status, phenutils |
| 5 | `media` | Bilder, Streams, Starboard, Audio, Links | 20 | image, streams, starboard, linkquoter, audio, imagemaker, imgflip, apngfilter, addimage, reddit, tweets, spotify, twitch, nasa, draw, emojimixup, eventposter, pfpimgen, webhook, autoping |
| 6 | `gaming` | Game-Tracker, Statistiken, Integrationen | 12 | minecraft, karutadropleaderboard, disurlvotestracker, rumbleroyaleutils, rumblerotifier, runescape, destiny, hockey, fivemstatus, covidgraph, googletrends, stattrack |
| 7 | `support` | Tickets, Support, Hilfe | 5 | tickets, tickettool, reports, cmdchannel, clearchannel |
| 8 | `automation` | Auto-Antworten, Reaktionen, Buttons | 13 | customcom, reacttocommand, reminders, onlyallow, commandsbuttons, urlbuttons, rolesbuttons, dropdownstexts, personalreact, lastmentions, linkquoter, retrigger |
| 9 | `analytics` | Server-Stats, Uptime, Präsenz, Graphen | 13 | serverstats, uptime, guildstats, presencechart, disurlvotestracker, rumblerotifier, servsupporters, banchart, stattrack, betteruptime, covidgraph, googletrends, inviteblocklist |
| 10 | `security` | Anti-Nuke, Anti-Raid, Sicherheit | 11 | antinuke, security, automod, simplesanction, onlyallow, permissionslocker, cmdlog, caseinsensitive, antihonde, honeypot, altdentifier, ip |
| 11 | `economy` | Währung, Wetten, Slots, Handel | 3 | economy, alignment, servsupporters |
| 12 | `communication` | Übersetzung, Wetter, Zeit, Ping | 12 | translate, weather, timechannel, customping, disboardreminder, mentionprefix, getloc, dictionary, reach, ip, madtranslate |
| 13 | `integrations` | Externe APIs, Webhooks, Embeds | 16 | reddit, tweets, spotify, nasa, twitch, webhook, embedutils, discordedit, discordmodals, discordsearch, gistshandler, getdocs, codesnippets, pfpimgen, github, ghissues, fivemstatus, minecraft |
| 14 | `customization` | Embeds, Bilder, UI, Branding | 14 | embedutils, draw, emojimixup, eventposter, imagemaker, imgflip, apngfilter, addimage, hue, commandsbuttons, urlbuttons, rolesbuttons, dropdownstexts, editfile, ctxvar |
| 15 | `information` | Info-Befehle, Lookup, Suche | 13 | general, dictionary, getloc, discordsearch, seen, snipe, lastmentions, linkquoter, citation, status, ip, reach, embedutils |
| 16 | `role_management` | Rollen, Buttons, Temp-Rollen | 7 | rolesbuttons, temproles, memberprefix, roletools, roleutils, permissionslocker, viewpermissions |
| 17 | `logging` | Audit, Logs, Tracebacks | 8 | modlog, consolelogs, autotraceback, ctrlz, exportchannel, cmdlog, caseinsensitive, extendedmodlog |
| 18 | `backup` | Channel-Backup, Export | 2 | exportchannel, ctrlz |
| 19 | `fun_games` | Casual-Spiele, Minispiele | 20 | botsaysgame, fastclickgame, guessthecandygame, memorygame, blackteagame, acronymgame, wordlegame, rolloutgame, russianroulettegame, splitorstealgame, connect4, plaguegame, typeracer, petpet, bingo, cah, crabrave, elements, hockey, tarot, roleplay |
| 20 | `developer_tools` | Dev-Befehle, Eval, Debug | 20 | dev, devutils, consolelogs, autotraceback, ctrlz, ctxvar, editfile, gistshandler, codesnippets, lintcodes, runcode, sudo, embedutils, getdocs, discordedit, discordmodals, discordsearch, commandsbuttons, urlbuttons, dropdownstexts, rolesbuttons |
| 21 | `social` | Komplimente, Beleidigungen, Reaktionen, Starboard | 10 | compliment, insult, rekt, mock, personalreact, emojimixup, starboard, linkquoter, reacttocommand, retrigger |
| 22 | `events` | Event-Poster, Giveaways, Umfragen | 8 | eventposter, adventcalendar, servsupporters, disurlvotestracker, buttonpoll, rolesbuttons, urlbuttons, commandsbuttons, badges, guildstats |
| 23 | `minecraft` | Minecraft-Server-Tools | 2 | minecraft, kofitracker |
| 24 | `tickets` | Support-Tickets | 4 | tickets, tickettool, reports |
| 25 | `ai_tools` | AI, Spiele, Bots | 2 | cleverbot, notsobot |
| 26 | `voice` | Voice, Audio | 1 | audio |
| 27 | `fakes` | Fake-Identitäten | 1 | fakeidentities |
| 28 | `teams` | Team-Verwaltung | 1 | teams |
| 29 | `casino` | Glücksspiele | 2 | onepiecebounties, onepiecegame |
| 30 | `image_tools` | Bild-Manipulation | 8 | image, imagemaker, imgflip, apngfilter, addimage, hue, draw, emojimixup, pfpimgen |
| 31-55 | `weitere` | (siehe MAPPING.md) | ... | ... |

---

## Architektur Übersicht

```
emerald-bot/
├── emerald/                        # Hauptpaket (umbenannt von redbot/)
│   ├── core/                       # Kern-System
│   │   ├── bot.py                  # Emerald Bot Klasse (erweitert Red)
│   │   ├── core_commands.py        # Core-Befehle (setbot, slash, shutdown, etc.)
│   │   ├── _cli.py                 # CLI-Interface (emerald-Befehl)
│   │   ├── _cog_manager.py         # Modul-Manager (ModuleManager)
│   │   ├── _events.py              # Event-Handler (on_ready, on_message, etc.)
│   │   ├── _global_checks.py       # Globale Berechtigungsprüfungen
│   │   ├── _settings_caches.py     # Einstellungs-Caches (DisabledModuleCache)
│   │   ├── app_commands/           # Slash-Command-System
│   │   ├── commands/               # Präfix-Command-System
│   │   ├── config/                 # Konfigurations-System (Config)
│   │   ├── data_manager.py         # Datenpfad-Verwaltung
│   │   ├── i18n.py                 # Internationalisierung (Translator)
│   │   ├── logging.py              # Logging-System
│   │   ├── modlog.py               # Mod-Log-System
│   │   ├── bank.py                 # Bank/Wirtschaft-System
│   │   ├── tree.py                 # Slash-Command-Tree (EmeraldTree)
│   │   ├── errors.py               # Fehler-Behandlung
│   │   ├── utils/                  # Hilfsfunktionen
│   │   └── ...
│   ├── modules/                    # 55 ULTIMATE Module
│   │   ├── moderation/
│   │   ├── server_management/
│   │   ├── entertainment/
│   │   ├── utility/
│   │   ├── media/
│   │   ├── gaming/
│   │   ├── support/
│   │   ├── automation/
│   │   ├── analytics/
│   │   ├── security/
│   │   ├── economy/
│   │   ├── communication/
│   │   ├── integrations/
│   │   ├── customization/
│   │   ├── information/
│   │   ├── role_management/
│   │   ├── logging/
│   │   ├── backup/
│   │   ├── fun_games/
│   │   ├── developer_tools/
│   │   ├── social/
│   │   ├── events/
│   │   ├── minecraft/
│   │   ├── tickets/
│   │   ├── ai_tools/
│   │   └── ...
│   ├── dashboard/                  # Flask Web-UI
│   │   ├── app.py                  # API-Endpunkte
│   │   ├── templates/
│   │   │   └── index.html          # Dashboard-UI
│   │   └── static/
│   │       ├── css/
│   │       ├── js/
│   │       └── emerald.png         # Bot-Icon
│   ├── locales/                    # Übersetzungen (de-DE default)
│   │   ├── de-DE.po
│   │   ├── en-US.po
│   │   └── ...
│   ├── vendored/                   # Discord-Ext-Menus
│   └── __main__.py                 # CLI-Einstiegspunkt
├── sources/                        # Original-Quellrepos (unverändert)
│   ├── red-discordbot/
│   ├── trusty-cogs/
│   ├── phen-cogs/
│   ├── aaa3a-cogs/
│   └── vex-cogs/
├── main.py                         # Pterodactyl-Einstiegspunkt
├── requirements.txt                # Python-Abhängigkeiten
├── pyproject.toml                  # Projekt-Konfiguration
├── .env.example                    # Beispiel-Konfiguration
├── .env                            # Echte Konfiguration (nicht in git)
├── CREDITS.md                      # Attribution
├── DECISIONS.md                    # Architekturentscheidungen
├── FINAL_REPORT.md                 # Test-Ergebnisse
├── OVERALL.md                      # Diese Datei
├── PTERODACTYL.md                  # Deploy-Anleitung
└── docs/
    ├── MAPPING.md                  # Cog-zu-Modul-Mapping
    └── ...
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
--dev                    # Dev-Modus (lädt Dev-Cog)
--instance-name NAME     # Instanz-Name
--overwrite-existing     # Bestehende Instanz überschreiben
```

### Event-System (`core/_events.py`)

**on_ready Event:**
1. Bot erscheint online
2. Lädt gespeicherte Aktivität (`_apply_bot_appearance`)
3. Sendet Startup-DM an Owner mit verfügbaren DM-Befehlen
4. Startet Dashboard-Thread
5. Setzt `_red_ready` Flag

**on_message Event:**
1. Prüft ob Nachricht ein Befehl ist
2. Prüft Berechtigungen (DM-Admin, Slash-Only)
3. Führt Befehl aus

---

## Modul-System

### Überblick

**55 ULTIMATE Module** mit **200+ Features** aus 203 Source-Cogs.

**Prinzipien:**
- Kein 1:1 Cog-zu-Modul-Mapping
- Jedes ULTIMATE Modul bündelt mehrere related Features
- 100% Feature-Coverage (kein Feature geht verloren)
- Duplikate werden zu besseren Modulen gemerged

### Modul-Manager (`core/_cog_manager.py`)

```python
SYSTEM_MODULES = set()  # Keine System-Module (alles in Core)

GUILD_MODULES = {
    "admin", "ai_tools", "alias", "aliases", "analytics",
    "audio", "automation", "backup", "calculator", "cleanup",
    "communication", "customcom", "customization", "developer_tools",
    "economy", "entertainment", "events", "filter", "fun",
    "fun_games", "gaming", "general", "image", "image_tools",
    "information", "integrations", "linkquoter", "logging",
    "media", "minecraft", "misc", "mod", "moderation",
    "modlog", "mutes", "permissions", "reacttocommand", "reminders",
    "reports", "role_management", "security", "server_management",
    "serverstats", "social", "starboard", "streams", "support",
    "tags", "tickets", "translate", "trivia", "uptime",
    "utility", "voice", "warnings",
}

MODULES_ENABLED_BY_DEFAULT = GUILD_MODULES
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

### Per-Guild-Modul-System

```
1. Bot startet
2. Lädt alle Module (55 Stück)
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

---

## Dashboard

### Überblick

Das Dashboard ist eine **Flask-Webanwendung**, die in einem separaten Thread läuft:

- **Bind**: `0.0.0.0:$DASH_PORT` (Standard: 2504)
- **Theme**: Emerald Grün (#50C878)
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
- **Guild-Module**: Alle 55 Module anzeigen, togglen per Guild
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
- **Einstellungen** pro Modul anzeigen/bearbeiten
- **Sprache** der Guild ändern

### Berechtigungen

- **Owner**: Volle Kontrolle über alle Guilds, global
- **Guild-Admin**: Kann Module in seiner Guild verwalten
- **Mitglieder**: Keine Modul-Verwaltung

---

## Komplettes Kommando-Verzeichnis

### Slash-Commands (Guild-Admins)

```bash
# Modul-Verwaltung
/guildmodules enable <module>
/guildmodules disable <module>
/guildmodules list

# Moderation (Beispiel)
/moderation ban <user> [reason]
/moderation kick <user> [reason]
/moderation mute <user> <duration>
/moderation warn <user> <reason>
/moderation filter add <word>
/moderation automod enable
/moderation modlog view

# Server-Verwaltung (Beispiel)
/server_management alias add <alias> <command>
/server_management customcom add <name> <response>
/server_management roles add <role>
/server_management cleanup <amount>

# Unterhaltung (Beispiel)
/entertainment 8ball <question>
/entertainment trivia start
/entertainment economy balance
/entertainment game <game_name>

# Utility (Beispiel)
/utility ping
/utility serverinfo
/utility userinfo
/utility weather <city>
/utility translate <text> <lang>
/utility remind <time> <message>

# Media (Beispiel)
/media image <query>
/media starboard setup
/media audio play <query>

# Gaming (Beispiel)
/gaming minecraft <server>
/gaming runescape <player>

# Support (Beispiel)
/support ticket create <subject>
/support ticket close <id>

# Und weiteres...
```

### DM-Befehle (Owner only, Präfix: `!`)

```bash
# Bot-Erscheinung
!setbot name <name>
!setbot activity <type> <name>
!setbot colors <primary> <secondary>
!setbot icon <path>
!setbot reset

# Bot-Steuerung
!shutdown [silently]
!restart [silently]
!slash sync [guild]

# Modul-Verwaltung
!slash enable <command> <type>
!slash disable <command> <type>
!slash list
!slash enablecog <cog_names...>
!slash disablecog <cog_names...>

# Server-Verwaltung
!set prefix <prefix>
!set locale <locale>
!set serverdescription <text>

# Und weiteres...
```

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

### Bot-Erscheinung Config

```python
# Globale Config-Keys
bot_name = "Emerald Bot"
bot_icon = "/static/emerald.png"
bot_color_primary = "#50C878"
bot_color_secondary = "#2E8B57"
activity_type = "playing"
activity_name = "Emerald Bot"
```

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
2. Lädt alle Module (55 Stück)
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

## Performance

### Benchmarks

| Metric | Result | Limit | Status |
|--------|--------|-------|--------|
| Startup time | 2.8s | < 60s | ✅ PASS |
| Idle RAM | ~200 MB | < 500 MB | ✅ PASS |
| Dashboard /health | < 50ms | < 200ms | ✅ PASS |
| Bot startup + module load | 2.8s | < 60s | ✅ PASS |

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

## Datei-Struktur

### Wichtige Dateien

| Datei | Beschreibung |
|-------|-------------|
| `main.py` | Pterodactyl-Einstiegspunkt |
| `emerald/__main__.py` | CLI-Einstiegspunkt |
| `emerald/core/bot.py` | Emerald Bot Klasse |
| `emerald/core/core_commands.py` | Core-Befehle |
| `emerald/core/_cog_manager.py` | Modul-Manager |
| `emerald/core/_events.py` | Event-Handler |
| `emerald/core/_global_checks.py` | Berechtigungs-Checks |
| `emerald/dashboard/app.py` | Dashboard API |
| `emerald/dashboard/templates/index.html` | Dashboard UI |
| `emerald/modules/*/` | 55 ULTIMATE Module |
| `docs/MAPPING.md` | Cog-zu-Modul-Mapping |
| `DECISIONS.md` | Architekturentscheidungen |
| `FINAL_REPORT.md` | Test-Ergebnisse |
| `OVERALL.md` | Diese Datei |

---

## API-Referenz

### Authentifizierung

Alle Admin-Endpunkte erfordern OAuth2-Authentifizierung.

**Login:**
```
GET /login → Redirect zu Discord OAuth2
GET /oauth/callback?code=... → Speichert Session
```

**Session prüfen:**
```
GET /api/auth/check → {"authenticated": true/false, "user": {...}, "is_owner": true/false}
```

### Guild-Endpunkte

```
GET /api/guilds → [{"id": "...", "name": "...", "icon": "..."}]
GET /api/guilds/<id>/modules → {"modules": [...], "total": 55}
POST /api/guilds/<id>/modules/<name> → {"module": "...", "enabled": true/false}
GET /api/guilds/<id>/modules/<name>/settings → {"module": "...", "settings": {...}}
POST /api/guilds/<id>/modules/<name>/settings → {"updated": true}
GET /api/guilds/<id>/locales → {"guild_id": "...", "current_locale": "...", "available_locales": [...]}
POST /api/guilds/<id>/locales → {"updated": true}
```

### Admin-Endpunkte

```
GET /api/admin/status → {"guilds": [...], "guild_count": 0, "user_count": 0, "latency": 0, "modules_total": 55}
POST /api/admin/shutdown → {"status": "shutting down"}
POST /api/admin/restart → {"status": "restarting"}
POST /api/admin/sync → {"synced": 0}
GET /api/admin/sync/status → {"last_sync": "...", "synced_commands": 0}
GET /api/admin/appearance → {"bot_name": "...", "activity_type": "...", ...}
POST /api/admin/appearance → {"updated": true}
GET /api/admin/invite → {"invite_url": "...", "scopes": [...], "permissions": 0}
GET /api/admin/logs → {"logs": [...], "total": 0}
GET /api/admin/locales → {"locales": [...]}
```

### Health-Endpunkte

```
GET /health → {"status": "ok", "app": "Emerald Bot", "version": "3.5.0"}
GET /api/health/detailed → {"status": "ok", "uptime": "...", "guilds": 0, "users": 0, "latency_ms": 0, "modules_loaded": [...], "modules_disabled": [...], "memory_rss_mb": 0, "memory_vms_mb": 0, "cpu_percent": 0}
```

---

## Troubleshooting

### Bot startet nicht

**Problem:** `python main.py` zeigt Fehler

**Lösung:**
1. Prüfe `.env` Datei: `cat .env`
2. Prüfe Token: `echo $TOKEN`
3. Prüfe Logs: `tail -f /home/container/reddash.log`
4. Prüfe Port: `netstat -tlnp | grep 2504`

### Dashboard nicht erreichbar

**Problem:** `curl http://127.0.0.1:2504` zeigt keine Antwort

**Lösung:**
1. Prüfe ob Bot läuht: `ps aux | grep python`
2. Prüfe Dashboard-Thread: `grep dashboard /home/container/reddash.log`
3. Prüfe Port: `netstat -tlnp | grep 2504`
4. Prüfe Firewall: `ufw status`

### Module laden nicht

**Problem:** Module werden nicht geladen

**Lösung:**
1. Prüfe Modul-Pfad: `ls emerald/modules/<module>/`
2. Prüfe `__init__.py`: `cat emerald/modules/<module>/__init__.py`
3. Prüfe Imports: `python -c "import emerald.modules.<module>"`
4. Prüfe Logs: `grep -i error /home/container/reddash.log`

### Slash-Commands erscheinen nicht

**Problem:** Slash-Commands werden nicht in Discord angezeigt

**Lösung:**
1. Führe Sync aus: `!slash sync` oder `/sync`
2. Prüfe Berechtigungen: Bot braucht `applications.commands` Scope
3. Prüfe Guild-Permissions: Bot braucht Admin-Rechte
4. Warte bis zu 1 Stunde (Discord-Cache)

### OAuth2 funktioniert nicht

**Problem:** Dashboard-Login schlägt fehl

**Lösung:**
1. Prüfe `DASH_CLIENT_ID` und `DASH_CLIENT_SECRET` in `.env`
2. Prüfe Redirect-URI in Discord Developer Portal
3. Prüfe Dashboard-URL: muss mit `redirect_uri` übereinstimmen
4. Prüfe Logs: `grep -i oauth /home/container/reddash.log`

---

## Bekannte Einschränkungen

1. **AAA3A_utils**: Patched für Emerald-Imports, aber Upstream-Änderungen könnten brechen
2. **discord.py Version**: 2.7.1 required für `AppInstallationType` etc.
3. **Downloader**: Entfernt (R3)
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
*Module: 55 ULTIMATE Module*  
*Features: 200+ aus 203 Source-Cogs*
