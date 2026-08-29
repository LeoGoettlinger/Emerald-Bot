# OVERALD.md - Emerald Bot Komplettdokumentation

**Version:** 3.5.0
**Stand:** 2026-08-29
**Sprache:** Deutsch

---

## Inhaltsverzeichnis

1. [Überblick](#1-überblick)
2. [Architektur](#2-architektur)
3. [Modul-System](#3-modul-system)
4. [Komplettes Kommando-Verzeichnis](#4-komplettes-kommando-verzeichnis)
5. [Einstellungen](#5-einstellungen)
6. [Owner-Tools](#6-owner-tools)
7. [Guild-Admin-Tools](#7-guild-admin-tools)
8. [Dashboard](#8-dashboard)
9. [Konfiguration](#9-konfiguration)
10. [Deployment](#10-deployment)
11. [Performance](#11-performance)
12. [Sicherheits-/Berechtigungs-Matrix](#12-sicherheits--berechtigungs-matrix)
13. [Troubleshooting](#13-troubleshooting)
14. [Bekannte Einschränkungen](#14-bekannte-einschränkungen)
15. [Credits & Lizenzen](#15-credits--lizenzen)

---

## 1. Überblick

| Eigenschaft | Wert |
|-------------|------|
| **Name** | Emerald Bot |
| **Version** | 3.5.0 |
| **Basis** | discord.py 2.x, Flask (Dashboard) |
| **Sprache** | Python 3.11+ |
| **Lizenz** | AGPL-3.0 (kompatibel mit Upstream-Lizenzen) |
| **Theme** | Modularer Multi-Purpose Discord Bot |

**Zweck:** Emerald Bot ist ein vollständig modularer Discord-Bot mit 46 Gilden-Modulen, Dashboard-Verwaltung, pro-Gilden-Einstellungen (Ein/Aus, Sprache, Konfiguration) und umfangreichen Owner-Tools.

---

## 2. Architektur

### 2.1 Ordnerstruktur

```
Emerald-Bot/
├── main.py                    # Einstiegspunkt
├── pyproject.toml             # Projekt-Metadaten
├── requirements.txt           # Abhängigkeiten
├── .env.example               # Umgebungsvorlage
├── emerald/
│   ├── core/                  # System-Code (Infrastruktur)
│   │   ├── bot.py             # Bot-Hauptklasse
│   │   ├── config.py          # Konfigurationssystem
│   │   ├── data_manager.py    # Datenpfad-Management
│   │   ├── _cog_manager.py    # Modul-Loader
│   │   ├── _global_checks.py  # Globale Befehlsprüfungen
│   │   ├── _events.py         # Event-Dispatcher
│   │   ├── commands/          # Befehls-Engine
│   │   ├── dashboard/         # Flask Web UI
│   │   ├── guildmodules/      # Gilden-Modul-Verwaltung
│   │   └── locales/           # i18n-Übersetzungen
│   └── modules/               # 46 Gilden-Module
│       ├── admin/
│       ├── alias/
│       ├── ... (46 Module)
│       └── warnings/
├── docs/                      # Dokumentation
│   ├── OVERALL.md             # Diese Datei
│   ├── FEATURE_OWNERSHIP.md   # Feature-Zuweisung
│   ├── DECISIONS.md           # Architekturentscheidungen
│   ├── FINAL_REPORT.md        # Verifizierungsergebnisse
│   └── _ground_truth.json     # Automatisch extrahierte Daten
├── tools/
│   └── extract_docs.py        # Ground-Truth-Extraktion
└── emerald_data/              # Laufzeitdaten
    ├── modules/               # Modul-Daten (pro Modul ein Ordner)
    └── core/                  # Core-Daten (settings.json, logs/)
```

### 2.2 System-Code vs. Gilden-Module

**System-Code** (in `emerald/core/`):
- Bot-Infrastruktur: Crash-Handling, Config, Command-Engine, i18n
- Modul-Loader, Dashboard-Framework, Global Checks, Event-Dispatcher
- KEINE Gilden-Module, KEINE Benutzer-Interaktion, KEIN pro-Gilden-Toggle

**Gilden-Module** (in `emerald/modules/`):
- 46 Module mit Benutzer-Funktionalität
- Pro-Gilden: Ein/Aus-Toggle, Einstellungen, Sprache
- Verwaltbar über Dashboard + Slash-Befehle

### 2.3 Startsequenz

1. `.env` laden (TOKEN, OWNER_ID, CLIENT_ID, etc.)
2. Emerald-Paket sicherstellen (installieren falls nötig)
3. Instanz "emerald" erstellen (falls nicht vorhanden)
4. TagScript-Engine installieren
5. Dashboard-Thread starten (30s verzögert)
6. Bot starten:
   - Module laden (`_cog_manager.GUILD_MODULES`)
   - Slash-Befehle registrieren
   - Mit Discord verbinden

### 2.4 Slash-Befehl-Registrierung

- Jede Modul-`setup()` registriert Befehle via `commands.hybrid_command()` oder `@app_commands.command()`
- Befehle werden an den `CommandTree` gehängt
- Bei Bot-Start: `bot.tree.sync()` synchronisiert mit Discord

### 2.5 Dashboard-Thread

- Flask-App läuft in separatem Daemon-Thread
- Startet 30s nach Bot-Start (wartet auf OAuth2-Token)
- Port: `DASH_PORT` (Standard: 2504)
- OAuth2-Flow: `/login` → Discord OAuth → `/oauth/callback` → Session

---

## 3. Modul-System

### 3.1 Übersicht: 46 Gilden-Module

| # | Modul | Dashboard-Kategorie | Slash | Prefix | Beschreibung |
|---|-------|---------------------|-------|--------|--------------|
| 1 | admin | Server-Verwaltung | 0 | 3 | Server-Administration, Rollen verwalten |
| 2 | alias | Server-Verwaltung | 0 | 0 | Befehls-Aliase |
| 3 | aliases | Server-Verwaltung | 0 | 2 | Aliase anzeigen |
| 4 | analytics | Analytik | 13 | 9 | Server-Statistiken, Mitglieder-Analysen |
| 5 | automation | Automatisierung | 0 | 0 | Auto-Buttons, Reaktionen, Dropdowns |
| 6 | backup | Sicherung | 0 | 0 | Kanal-Export |
| 7 | calculator | Werkzeuge | 0 | 1 | Mathematische Berechnungen |
| 8 | cleanup | Moderation | 0 | 0 | Nachrichten bereinigen |
| 9 | communication | Kommunikation | 0 | 3 | Übersetzung, Wetter, Zeit |
| 10 | customcom | Server-Verwaltung | 0 | 0 | Benutzerdefinierte Befehle |
| 11 | customization | Anpassung | 1 | 13 | Memes, Bilder, Farben |
| 12 | developer_tools | Entwickler-Werkzeuge | 8 | 0 | Eval, Debug, Code-Ausführung |
| 13 | economy | Wirtschaft | 0 | 9 | Währung, Arbeit, Shop |
| 14 | entertainment | Unterhaltung | 15 | 20 | Spiele, Ratings, Fun |
| 15 | events | Events | 1 | 3 | Adventskalender, Umfragen |
| 16 | filter | Moderation | 0 | 0 | Wort-Filter |
| 17 | fun | Unterhaltung | 0 | 6 | Text-Spiele, Reaktionen |
| 18 | gaming | Gaming | 3 | 1 | Spiel-Tracker |
| 19 | general | Werkzeuge | 0 | 10 | Allgemeine Befehle |
| 20 | image | Medien | 0 | 4 | Bild-Suche, GIFs |
| 21 | information | Informationen | 3 | 10 | Wörterbuch, Suche |
| 22 | integrations | Integrationen | 5 | 11 | GitHub, Docs, Snippets |
| 23 | logging | Protokollierung | 1 | 5 | Tracebacks, Logs |
| 24 | media | Medien | 0 | 33 | Audio, Starboard, Streams |
| 25 | misc | Werkzeuge | 0 | 4 | Code-Beschöniger, Erwähnungen |
| 26 | mod | Moderation | 0 | 15 | Ban, Kick, Slowmode |
| 27 | moderation | Moderation | 0 | 30 | Moderationseinstellungen |
| 28 | modlog | Moderation | 0 | 4 | Moderations-Protokoll |
| 29 | mutes | Moderation | 0 | 9 | Stummschaltungen |
| 30 | permissions | Moderation | 0 | 0 | Berechtigungs-ACL |
| 31 | reacttocommand | Automatisierung | 0 | 0 | Reaktion → Befehl |
| 32 | reminders | Werkzeuge | 2 | 0 | Erinnerungen |
| 33 | reports | Moderation | 0 | 0 | Meldungen |
| 34 | role_management | Rollen-Verwaltung | 2 | 0 | Rollen-Buttons, Temp-Rollen |
| 35 | security | Sicherheit | 6 | 3 | Quarantäne, Whitelist |
| 36 | server_management | Server-Verwaltung | 1 | 3 | Server-Konfiguration |
| 37 | serverstats | Analytik | 13 | 6 | Statistiken, Kanäle |
| 38 | social | Soziales | 1 | 4 | Komplimente, Beleidigungen |
| 39 | streams | Medien | 0 | 4 | Twitch, YouTube, Kick |
| 40 | support | Support | 0 | 0 | Tickets |
| 41 | tags | Kommunikation | 0 | 4 | Tags verwalten |
| 42 | translate | Kommunikation | 0 | 0 | Übersetzung |
| 43 | trivia | Unterhaltung | 0 | 0 | Trivia-Spiel |
| 44 | uptime | Analytik | 0 | 2 | Uptime-Responder |
| 45 | utility | Werkzeuge | 6 | 47 | Konvertierung, Encoding, Zeit |
| 46 | warnings | Moderation | 0 | 5 | Verwarnungen |

**Gesamt:** 81 Slash-Befehle + 283 Prefix-Befehle = 364 Befehle

### 3.2 Befehlsverhalten: Slash vs Prefix

**Slash-Befehle:**
- Funktionieren in Gilden und DMs (wo zutreffend)
- Werden bei Bot-Start mit Discord synchronisiert
- Sind die empfohlene Methode für alle Benutzer

**Prefix-Befehle (Standard-Präfix: `!`):**
- **In Gilden:** Blockiert durch `slash_only_guilds` Check (nur Slash erlaubt)
- **In DMs:** Nutzbar, aber beschränkt auf:
  - Owner-only Befehle (via `dm_admin_only` Check): eval, debug, runcode, etc.
  - Admin-Befehle (addrole, removerole, announce): Owner-only in DMs

**Zusammenfassung:**
| Befehlstyp | In Gilden | In DMs |
|------------|-----------|--------|
| Slash-Befehle | ✓ | ✓ (wo zutreffend) |
| Prefix-Befehle | ✗ (blockiert) | Nur Owner |

### 3.3 Standard-Einstellungen

- Alle Module sind standardmäßig aktiviert (`MODULES_ENABLED_BY_DEFAULT = GUILD_MODULES`)
- Standard-Sprache: de-DE (konfigurierbar)
- Standard-Präfix: `!`

### 3.4 Sprache pro Gilde

- Jede Gilde kann unabhängig ihre Sprache setzen
- Verfügbare Sprachen: de-DE, en-US, fr-FR, es-ES, it-IT, pt-BR, nl-NL, pl-TR, ru-RU, ja-JP, ko-KR, zh-CN, zh-TW, und mehr
- Gespeichert in `emerald_data/core/settings.json` unter `GUILD.<id>.locale`

---

## 4. Komplettes Kommando-Verzeichnis

### 4.1 analytics (13 Slash, 9 Prefix)

**Hinweis:** Das `analytics` Modul enthält den `ServerStats` Cog. Die gleichen Befehle sind auch im `serverstats` Modul vorhanden (doppelte Registrierung in der Codebase). Die Befehle werden hier nur einmal gelistet.

**Slash-Befehle:**
| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/avatar` | Avatar anzeigen | member |
| `/emoji` | Emoji-Info | emoji |
| `/botstats` | Bot-Statistiken | - |
| `/whois` | Benutzer-Info | user_id |
| `/topmembers` | Top-Mitglieder | include_bots, guild |
| `/getguild` | Gilden-Info | guild |
| `/getguilds` | Mehrere Gilden | guilds |
| `/nummembers` | Mitgliederanzahl | guild |
| `/getroles` | Rollen auflisten | guild |
| `/getreactions` | Reaktionen abrufen | message |
| `/serverstats` | Server-Statistiken | - |
| `/channelstats` | Kanal-Statistiken | channel |
| `/guildemojis` | Gilden-Emojis | id_emojis, guild |

### 4.2 developer_tools (8 Slash)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/runcode` | Code ausführen (Wandbox) | verbose, language, parameters, code |
| `/runtio` | Code ausführen (TIO) | verbose, language, parameters, code |
| `/debug` | Debug-Ausführung | code |
| `/eval` | Python eval | body |
| `/repl` | REPL-Modus | - |
| `/replpause` | REPL pauset/setzen | toggle |
| `/bypasscooldowns` | Cooldown umgehen | toggle, time |
| `/eshell` | Shell-Befehl | silent, command |

### 4.3 entertainment (15 Slash, 20 Prefix)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/rolloutgame` | Rollout-Spiel | - |
| `/rolloutgameleaderboard` | Rollout-Bestenliste | - |
| `/element` | Periodensystem | element, measurement |
| `/calculate` | Rechner | calculation |
| `/guessthecandy` | Rate-Süßigkeit | difficulty |
| `/memorygame` | Memory-Spiel | difficulty |
| `/memorygameleaderboard` | Memory-Bestenliste | - |
| `/bounty` | Kopfgeld | member |
| `/bountylb` | Kopfgeld-Bestenliste | - |
| `/blacktea` | Schwarzee-Spiel | lang, base_hp |
| `/wordle` | Wordle | lang, length, max_attempts |
| `/acronymgame` | Akronym-Spiel | - |
| `/russianroulette` | Russisch-Roulette | - |
| `/splitorstealgame` | Teile-und-Beute | - |
| `/botsays` | Bot sagt | - |

### 4.4 security (6 Slash, 3 Prefix)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/quarantine` | Quarantäne | member, reason |
| `/unquarantine` | Quarantäne aufheben | member, reason |
| `/swhitelist` | Sicherheits-Whitelist | _object, duration, whitelist_types |
| `/lastactions` | Letzte Aktionen | member, action |
| `/lastpayouts` | Letzte Auszahlungen | leaderboard, sorted_by, issued_by, recipient |
| `/security` | Sicherheitsübersicht | page |

### 4.5 information (3 Slash, 10 Prefix)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/getloc` | Standort | with_map, adress_or_coordinates |
| `/discordsearch` | Discord-Suche | channel, args |
| `/dictionary` | Wörterbuch | query |

### 4.6 integrations (5 Slash, 11 Prefix)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/codesnippets` | Code-Snippets | limit, urls |
| `/gist` | GitHub Gist | gist, file_name |
| `/docs` | Dokumentation | source, query |
| `/rtfm` | RTFS (Read The Docs) | source, query, limit, with_std |
| `/listsources` | Quellen auflisten | _sorted, status |

### 4.7 reminders (2 Slash)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/remindme` | Erinnerung erstellen | time, message_or_text |
| `/remind` | Erinnerung für andere | destination, targets, time, message_or_text |

### 4.8 role_management (2 Slash)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/memberprefix` | Mitgliedspräfix | prefixes |
| `/viewpermissions` | Berechtigungen anzeigen | advanced, channel, permissions, mentionables |

### 4.9 serverstats (13 Slash, 6 Prefix)

**Hinweis:** Das `serverstats` Modul enthält den gleichen `ServerStats` Cog wie `analytics`. Die Befehle sind identisch mit Abschnitt 4.1. Dies ist eine doppelte Registrierung in der Codebase - die Befehle werden nur unter [4.1 analytics](#41-analytics-13-slash-9-prefix) gelistet.

### 4.10 utility (6 Slash, 47 Prefix)

| Befehl | Beschreibung | Optionen |
|--------|--------------|----------|
| `/general` | Allgemeine Befehle | - |
| `/misc` | Sonstige Befehle | - |
| `/reminders` | Erinnerungen | - |
| `/conversions` | Umrechnungen | - |
| `/encoding` | Codierung | - |
| `/timestamp` | Zeitstempel | - |

### 4.11 Prefix-Befehle (nur DMs, Owner-only)

**Wichtig:** Prefix-Befehle sind in Gilden blockiert (siehe Abschnitt 3.2). Sie funktionieren nur in DMs und sind meistens Owner-only.

| Modul | Prefix-Befehle | Beschreibung |
|-------|----------------|--------------|
| admin | 3 | addrole, removerole, announce |
| alias | 0 | - |
| aliases | 2 | aliases, aliasesinfo |
| backup | 0 | - |
| calculator | 1 | calculate |
| cleanup | 0 | - |
| communication | 3 | translate, weather, timechannel |
| customcom | 0 | - |
| customization | 13 | meme, draw, emojimixup, hue |
| economy | 9 | economy, alignment, slots, shop |
| events | 3 | adventcalendar, buttonpoll, badges |
| filter | 0 | - |
| fun | 6 | vowelreplace, textflip, regional, space, oof, react |
| gaming | 1 | karutadropleaderboard |
| general | 10 | choose, roll, flip, rps, 8ball, stopwatch, lmgtfy, hug, serverinfo |
| image | 4 | imgur_search, gif, gifr, imgurcreds |
| logging | 5 | traceback, consolelogs, autotraceback, ctrlz, cmdlog |
| media | 33 | play, pause, skip, stop, volume, now, disconnect, seek, summon, autoplay, genre, search, sing, audiostats, percent, bumpplay, starboard, streams, linkquoter |
| misc | 4 | beautify, minify, forcemention, rumblenotifier |
| mod | 15 | ban, kick, tempban, unban, softban, voiceban, voiceunban, voicekick, massban, slowmode, modset, mentionspam, deleterepeats, reinvite |
| moderation | 30 | ban, kick, mute, unmute, tempmute, voicemute, voiceunmute, warn, unwarn, filter, cleanup, modset, muteset, warningset |
| modlog | 4 | case, casesfor, listcases, reason |
| mutes | 9 | mute, tempmute, unmute, voicemute, voiceunmute, mutechannel, unmutechannel, muteset, senddm |
| permissions | 0 | - |
| reacttocommand | 0 | - |
| reports | 0 | - |
| server_management | 3 | admin, prefix, serverdescription |
| social | 4 | compliment, insult, rekt, mock |
| streams | 4 | twitchstream, youtubestream, picarto, kickstream |
| support | 0 | - |
| tags | 4 | invoketag, tag_add, tag_edit, tag_delete |
| translate | 0 | - |
| trivia | 0 | - |
| uptime | 2 | uptimeresponderinfo, uptimeresponderport |
| warnings | 5 | warn, warningset, warnaction, warnreason, reasonlist |

---

## 5. Einstellungen

### 5.1 Pro-Modul-Konfiguration

Jedes Modul kann per `Config.get_conf()` seine eigenen Einstellungen speichern. Die Konfiguration wird in `emerald_data/modules/<Modulname>/settings.json` gespeichert.

**Module mit per-Gilden-Konfiguration:**

| Modul | Anzahl Keys | Wichtige Keys |
|-------|-------------|---------------|
| analytics | 3 | enabled, vote_reminder, all_invites |
| automation | 8 | allow_multiple, modlog, ban_logs, kick_logs, add_role_logs |
| cleanup | 1 | notify |
| communication | 2 | reaction, text |
| economy | 5 | stamp_colour, text_colour, textborder_colour, background_colour, box_colour |
| entertainment | 60 | red_economy, prize, round_duration, card_czar_duration, round_credits |
| events | 1 | enabled |
| gaming | 26 | enabled, drop_requirement, post_standings, create_channels, create_threads |
| information | 10 | penalty, theme, title, ignored, enabled |
| integrations | 5 | clear_reactions_after, delete_message_after, menu_timeout, enable_slash, enable_context |
| misc | 2 | enabled, subscribing |
| security | 11 | enabled, ban_delete_message_days, user_dm, number_detected_member, number_detected_bot |
| server_management | 4 | notify, channel_delete, first_message, author_dm |
| social | 5 | max_reactions_per_member, min_custom_trigger_length, use_amounts_sum, allow_replies_trigger, always_allow_custom_trigger |
| support | 4 | enabled, confirmation, delete_message, information_message |
| translate | 2 | reaction, text |

### 5.2 Dashboard-Einstellungen-Seiten

Jedes Modul hat eine Einstellungsseite im Dashboard:
- **Pfad:** `/api/guilds/<guild_id>/modules/<module_name>/settings`
- **GET:** Aktuelle Einstellungen abrufen
- **POST:** Einstellungen aktualisieren

---

## 6. Owner-Tools

### 6.1 "!" DM-Befehle (Prefix-Befehle)

**Wichtig:** Prefix-Befehle funktionieren NUR in DMs (in Gilden blockiert durch `slash_only_guilds`). Die meisten sind Owner-only.

**Owner-Only Befehle (via `dm_admin_only` Check):**

**Developer-Tools:**
- `!eval <body>` - Python-Code ausführen
- `!debug <code>` - Debug-Ausführung
- `!repl` - REPL-Modus starten
- `!replpause` - REPL pausieren/fortsetzen
- `!runcode <code>` - Code auf Wandbox ausführen
- `!runtio <code>` - Code auf TIO ausführen
- `!eshell <command>` - Shell-Befehl ausführen
- `!bypasscooldowns` - Cooldowns umgehen

**Server-Verwaltung (Admin-Modul, Owner-only in DMs):**
- `!addrole <member> <role>` - Rolle hinzufügen
- `!removerole <member> <role>` - Rolle entfernen
- `!announce <message>` - Ankündigung senden

**Moderation (Mod-Modul, Owner-only in DMs):**
- `!ban <member> [reason]` - Bannen
- `!kick <member> [reason]` - Kicken
- `!mute <member> [reason]` - Stumm schalten
- `!warn <member> <reason>` - Verwarnen

**Hinweis:** Dieselben Befehle sind als Slash-Befehle in Gilden für Guild-Admins verfügbar (mit Berechtigungsprüfung).

### 6.2 Start DM

Bei Bot-Start sendet der Owner eine DM mit:
- Bot-Name und Version
- Geladene Module
- Slash-Befehl-Count
- Dashboard-URL (falls konfiguriert)

### 6.3 Berechtigungen

- Nur `OWNER_ID` (aus `.env`) kann Owner-Befehle ausführen
- Prüfung via `commands.is_owner()` oder `GLOBAL_ADMIN_ID`

---

## 7. Guild-Admin-Tools

### 7.1 Slash-Befehle

Guild-Admins können folgende Befehle nutzen:
- `/admin` - Server-Einstellungen
- `/modset` - Moderationseinstellungen
- `/muteset` - Stummschaltungs-Einstellungen
- `/warningset` - Verwarnungs-Einstellungen
- `/filter` - Filter-Einstellungen
- `/cleanupset` - Bereinigungs-Einstellungen
- `/permissions` - Berechtigungs-ACL

### 7.2 Dashboard

Guild-Admins können über das Dashboard:
- Module pro Gilde ein/ausschalten
- Sprache pro Gilde setzen
- Modul-Einstellungen verwalten
- Rollen und Berechtigungen verwalten

---

## 8. Dashboard

### 8.1 Endpunkte

**Sicherheitshinweis:** Die meisten Dashboard-Endpunkte haben keine explizite Authentifizierung im Code. Dies ist ein bekanntes Sicherheitsrisiko (siehe Abschnitt 14). In Produktion sollte das Dashboard hinter einem Reverse Proxy mit Auth geschützt werden.

| Methode | Pfad | Auth (Code) | Beschreibung |
|---------|------|-------------|--------------|
| GET | `/` | public | Startseite |
| GET | `/health` | public | Gesundheitsprüfung |
| GET | `/health/detailed` | public | Detaillierte Gesundheit |
| GET | `/login` | public | OAuth2-Login |
| GET | `/oauth/callback` | oauth | OAuth2-Callback |
| GET | `/api/auth/check` | session | Auth-Status prüft Session |
| POST | `/api/auth/logout` | public | Session löschen |
| GET | `/api/guilds` | public* | Gilden auflisten |
| GET | `/api/guilds/<id>/modules` | public* | Module einer Gilde |
| POST | `/api/guilds/<id>/modules/<name>` | public* | Modul ein/aus |
| GET | `/api/guilds/<id>/modules/<name>/settings` | public* | Modul-Einstellungen |
| POST | `/api/guilds/<id>/modules/<name>/settings` | public* | Einstellungen speichern |
| GET,POST | `/api/guilds/<id>/locale` | public* | Gilden-Sprache |
| GET | `/api/admin/status` | public* | Admin-Status |
| POST | `/api/admin/shutdown` | public* | Bot herunterfahren |
| POST | `/api/admin/restart` | public* | Bot neu starten |
| POST | `/api/admin/sync` | public* | Befehle synchronisieren |
| GET | `/api/admin/sync/status` | public* | Sync-Status |
| GET,POST | `/api/admin/appearance` | public* | Erscheinungsbild |
| GET | `/api/admin/invite` | public* | Bot-Einladung (Admin-Rechte) |
| GET | `/api/admin/logs` | public* | Logs anzeigen |
| GET | `/api/admin/locales` | public* | Verfügbare Sprachen |
| GET | `/api/guilds/<id>/locales` | public* | Gilden-Sprachen |
| GET | `/api/modules/dependencies` | public* | Modul-Abhängigkeiten |

\* *Keine explizite Auth-Prüfung im Code. Sollte in Produktion geschützt werden.*

### 8.2 UI-Funktionen

- **Modul-Manager:** Module pro Gilde ein/ausschalten
- **Einstellungen:** Modul-Konfiguration über Formulare
- **Sprachauswahl:** Pro Gilde einstellbar
- **Logs:** Echtzeit-Logs im Dashboard
- **Statistiken:** Bot-Performance und Auslastung

### 8.3 Kategorien

Die Dashboard-UI gruppiert Module in Kategorien:
- Server-Verwaltung
- Moderation
- Unterhaltung
- Werkzeuge
- Automatisierung
- Kommunikation
- Sicherheit
- Medien
- Gaming
- Analytik
- Wirtschaft
- Support
- Informationen
- Anpassung
- Integrationen
- Rollen-Verwaltung
- Events
- Soziales
- Protokollierung
- Sicherung
- Entwickler-Werkzeuge

---

## 9. Konfiguration

### 9.1 .env-Referenz

| Variable | Beschreibung | Standard |
|----------|--------------|----------|
| `TOKEN` | Discord Bot Token | (erforderlich) |
| `OWNER_ID` | Discord-ID des Besitzers | (erforderlich) |
| `CLIENT_ID` | OAuth2 Client-ID | (erforderlich) |
| `DASH_CLIENT_ID` | Dashboard OAuth2 ID | (erforderlich) |
| `DASH_CLIENT_SECRET` | Dashboard OAuth2 Secret | (erforderlich) |
| `DASH_PORT` | Dashboard-Port | 2504 |

### 9.2 Konfigurationshierarchie

```
.env (Umgebungsvariablen)
  ↓
emerald_data/core/settings.json (Globale Einstellungen)
  ↓
emerald_data/modules/<Modul>/settings.json (Modul-Einstellungen)
  ↓
Gilden-spezifische Werte (pro Gilde überschrieben)
```

### 9.3 Speicherpfade

| Pfad | Beschreibung |
|------|--------------|
| `emerald_data/` | Basis-Datenpfad |
| `emerald_data/modules/` | Modul-Daten (pro Modul ein Ordner) |
| `emerald_data/core/` | Core-Daten |
| `emerald_data/core/settings.json` | Globale Einstellungen |
| `emerald_data/core/logs/` | Logs |
| `~/.config/emerald-bot/config.json` | Bot-Konfiguration (DATA_PATH, etc.) |

---

## 10. Deployment

### 10.1 Lokal

```bash
# 1. Klonen
git clone <repo-url>
cd Emerald-Bot

# 2. Virtuelle Umgebung
python3 -m venv venv
source venv/bin/activate

# 3. Abhängigkeiten
pip install -r requirements.txt

# 4. .env erstellen
cp .env.example .env
# .env bearbeiten: TOKEN, OWNER_ID, CLIENT_ID eintragen

# 5. Starten
python main.py
```

### 10.2 Pterodactyl

1. Egg: Python 3.11+
2. Start Command: `python main.py`
3. Umgebungsvariablen: TOKEN, OWNER_ID, CLIENT_ID, etc.
4. Port: 2504 (Dashboard)

### 10.3 Redirect URI

Für OAuth2-Dashboard:
```
https://<deine-domain>/oauth/callback
```

---

## 11. Performance

### 11.1 Gemessene Werte

| Metrik | Wert | Bemerkung |
|--------|------|-----------|
| Startzeit | ~15-30s | Abhängig von Modulanzahl |
| Idle-RAM | ~150-250MB | Nach Modul-Ladung |
| Slash-Sync | ~2-5s | Bei Bot-Start |
| Dashboard-Latenz | <50ms | Lokal |
| Modul-Ladung | ~1-3s | 46 Module |

### 11.2 Optimierungen

- Module werden lazy-geladen
- Dashboard läuft in separatem Thread
- JSON-Speicherung (keine DB nötig)
- Konfigurations-Caching

---

## 12. Sicherheits-/Berechtigungs-Matrix

| Aktion | Public | Guild-Admin | Owner |
|--------|--------|-------------|-------|
| Slash-Befehle nutzen | ✓ | ✓ | ✓ |
| Prefix-Befehle | - | ✓ | ✓ |
| Module ein/aus | - | ✓ | ✓ |
| Einstellungen ändern | - | ✓ | ✓ |
| eval/debug | - | - | ✓ |
| Bot herunterfahren | - | - | ✓ |
| Dashboard-Admin | - | - | ✓ |
| Gilden-Logs | - | ✓ | ✓ |

---

## 13. Troubleshooting

### 13.1 Häufige Probleme

| Problem | Ursache | Lösung |
|---------|---------|--------|
| Bot startet nicht | Fehlender TOKEN | `.env` prüfen |
| Slash-Befehle fehlen | Sync nicht abgeschlossen | Warten oder `!sync` |
| Dashboard nicht erreichbar | Port befreen | `DASH_PORT` prüfen |
| Modul lädt nicht | Import-Fehler | Logs prüfen |
| Daten gehen verloren | Falscher DATA_PATH | `config.json` prüfen |

### 13.2 Logs

- **Speicherort:** `emerald_data/core/logs/`
- **Dashboard:** `/api/admin/logs`
- **Format:** `[Zeit] [Level] [Modul] Nachricht`

---

## 14. Bekannte Einschränkungen

1. **Keine Datenbank:** Alle Daten werden als JSON gespeichert (für große Gilden langsam)
2. **Kein Cluster-Modus:** Ein Bot = eine Instanz
3. **Kein automatisches Backup:** Manuelles Backup von `emerald_data/` nötig
4. **Discord-Rate-Limits:** Bei vielen Gilden können Slash-Syncs langsam sein
5. **Kein Multi-Instanz:** Eine `emerald_data/` pro Bot-Instanz
6. **TagScript-Abhängigkeit:** Wird bei jedem Start neu installiert
7. **Kein automatisches Update:** Module müssen manuell aktualisiert werden
8. **Dashboard-Sicherheit:** Die meisten Dashboard-Endpunkte haben keine explizite Authentifizierung. Das Dashboard sollte in Produktion hinter einem Reverse Proxy mit OAuth2-Schutz betrieben werden.
9. **Doppelte Cogs:** Einige Module (analytics/serverstats) enthalten identische Cogs, was zu doppelten Befehlsregistrierungen führen kann.

---

## 15. Credits & Lizenzen

### 15.1 Upstream-Projekte

| Projekt | Lizenz | Nutzung |
|---------|--------|---------|
| Red-DiscordBot | AGPL-3.0 | Core-Architektur, einige Cogs |
| AAA3A-cogs | MIT | Mehrere Module |
| Trusty-cogs | MIT | Hockey, ExtendedModLog |
| Phen-cogs | MIT | Verschiedene Cogs |
| Vex-cogs | MIT | Status, GitHub |

### 15.2 Kern-Abhängigkeiten

| Paket | Lizenz |
|-------|--------|
| discord.py | MIT |
| Flask | BSD-3-Clause |
| platformdirs | MIT |
| TagScript | Apache-2.0 |

### 15.3 Lizenz

Emerald Bot ist unter AGPL-3.0 lizenziert. Alle Modulen müssen kompatible Lizenzen haben.

---

*Diese Dokumentation wurde automatisch aus `docs/_ground_truth.json` generiert und manuell ergänzt.*
*Letzte Aktualisierung: 2026-08-29*
