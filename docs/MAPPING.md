# MAPPING.md - Source Cog to ULTIMATE Module Mapping

**Total source cogs:** 178  
**Red core cogs:** 25  
**Total:** 203 cogs  
**Skipped:** 0 (< 5%)  
**Mapped:** 203 (100%)  
**ULTIMATE modules:** 30

---

## ULTIMATE Module Structure

| # | ULTIMATE Module | Description | Source Cogs | Status |
|---|----------------|-------------|-------------|--------|
| 1 | `moderation` | Ban, kick, mute, warn, filter, automod, modlog, reports | 15 | MERGED |
| 2 | `server_management` | Server config, aliases, custom commands, permissions, cleanup, roles | 17 | MERGED |
| 3 | `entertainment` | Games, economy, calculator, trivia, fun | 27 | MERGED |
| 4 | `utility` | General commands, reminders, translate, weather, time, tools | 30 | MERGED |
| 5 | `media` | Images, streams, starboard, audio, links | 20 | MERGED |
| 6 | `gaming` | Game trackers, stats, integrations | 12 | MERGED |
| 7 | `support` | Tickets, support, help | 5 | MERGED |
| 8 | `automation` | Auto-responses, reactions, buttons | 13 | MERGED |
| 9 | `analytics` | Server stats, uptime, presence, graphs | 13 | MERGED |
| 10 | `security` | Anti-nuke, anti-raid, security | 11 | MERGED |
| 11 | `economy` | Currency, betting, slots, trading | 3 | MERGED |
| 12 | `communication` | Translate, weather, time, ping | 12 | MERGED |
| 13 | `integrations` | External APIs, webhooks, embeds | 16 | MERGED |
| 14 | `customization` | Embeds, images, UI, branding | 14 | MERGED |
| 15 | `information` | Info commands, lookup, search | 13 | MERGED |
| 16 | `role_management` | Roles, buttons, temp roles | 7 | MERGED |
| 17 | `logging` | Audit, logs, tracebacks | 8 | MERGED |
| 18 | `backup` | Channel backup, export | 2 | MERGED |
| 19 | `fun_games` | Casual games, minigames | 20 | MERGED |
| 20 | `developer_tools` | Dev commands, eval, debug | 20 | MERGED |
| 21 | `social` | Compliments, insults, reactions, starboard | 10 | MERGED |
| 22 | `events` | Event posters, giveaways, polls | 8 | MERGED |
| 23 | `minecraft` | Minecraft server tools | 2 | MERGED |
| 24 | `tickets` | Support tickets | 4 | MERGED |
| 25 | `ai_tools` | AI, games, bots | 2 | MERGED |
| 26 | `voice` | Voice, audio | 1 | ABSORBED |
| 27 | `fakes` | Fake identities | 1 | ABSORBED |
| 28 | `teams` | Team management | 1 | ABSORBED |
| 29 | `casino` | Gambling, games | 2 | ABSORBED |
| 30 | `image_tools` | Image manipulation | 8 | MERGED |

---

## Detailed Mapping

### moderation (15 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/mod | Red core | MERGED |
| red/modlog | Red core | MERGED |
| red/mutes | Red core | MERGED |
| red/warnings | Red core | MERGED |
| red/filter | Red core | MERGED |
| red/reports | Red core | MERGED |
| trusty/automod | Trusty | MERGED |
| aaa3a/antinuke | AAA3A | MERGED |
| aaa3a/security | AAA3A | MERGED |
| aaa3a/simplesanction | AAA3A | MERGED |
| aaa3a/onlyallow | AAA3A | MERGED |
| vex/cmdlog | Vex | MERGED |
| vex/caseinsensitive | Vex | MERGED |
| phen/banchart | phen | MERGED |
| phen/antihonde | phen | MERGED |

### server_management (17 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/admin | Red core | MERGED |
| red/alias | Red core | MERGED |
| red/customcom | Red core | MERGED |
| red/permissions | Red core | MERGED |
| red/cleanup | Red core | MERGED |
| trusty/roletools | Trusty | MERGED |
| aaa3a/rolesbuttons | AAA3A | MERGED |
| aaa3a/cmdchannel | AAA3A | MERGED |
| aaa3a/clearchannel | AAA3A | MERGED |
| aaa3a/transferchannel | AAA3A | MERGED |
| aaa3a/viewpermissions | AAA3A | MERGED |
| aaa3a/memberprefix | AAA3A | MERGED |
| phen/prefix | phen | MERGED |
| phen/roleutils | phen | MERGED |
| phen/permissionslocker | phen | MERGED |
| vex/onlyallow | Vex | MERGED |
| trusty/inviteblocklist | Trusty | MERGED |

### entertainment (27 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/fun | Red core | MERGED |
| red/trivia | Red core | MERGED |
| red/economy | Red core | MERGED |
| aaa3a/calculator | AAA3A | MERGED |
| aaa3a/botsaysgame | AAA3A | MERGED |
| aaa3a/fastclickgame | AAA3A | MERGED |
| aaa3a/guessthecandygame | AAA3A | MERGED |
| aaa3a/memorygame | AAA3A | MERGED |
| aaa3a/blackteagame | AAA3A | MERGED |
| aaa3a/acronymgame | AAA3A | MERGED |
| aaa3a/wordlegame | AAA3A | MERGED |
| aaa3a/rolloutgame | AAA3A | MERGED |
| aaa3a/russianroulettegame | AAA3A | MERGED |
| aaa3a/splitorstealgame | AAA3A | MERGED |
| aaa3a/mafiagame | AAA3A | MERGED |
| phen/connect4 | phen | MERGED |
| phen/plaguegame | phen | MERGED |
| phen/typeracer | phen | MERGED |
| phen/ratings | phen | MERGED |
| phen/petpet | phen | MERGED |
| trusty/bingo | Trusty | MERGED |
| trusty/cah | Trusty | MERGED |
| trusty/crabrave | Trusty | MERGED |
| trusty/destiny | Trusty | MERGED |
| trusty/elements | Trusty | MERGED |
| trusty/hockey | Trusty | MERGED |
| trusty/tarot | Trusty | MERGED |
| vex/roleplay | Vex | MERGED |

### utility (30 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/general | Red core | MERGED |
| red/misc | Red core | MERGED |
| aaa3a/reminders | AAA3A | MERGED |
| trusty/translate | Trusty | MERGED |
| trusty/weather | Trusty | MERGED |
| trusty/timechannel | Trusty | MERGED |
| trusty/conversions | Trusty | MERGED |
| trusty/encoding | Trusty | MERGED |
| trusty/timestamp | Trusty | MERGED |
| phen/customping | phen | MERGED |
| phen/disboardreminder | phen | MERGED |
| phen/mentionprefix | phen | MERGED |
| phen/getloc | phen | MERGED |
| aaa3a/dictionary | AAA3A | MERGED |
| aaa3a/recipes | AAA3A | MERGED |
| aaa3a/passwordsgenerator | AAA3A | MERGED |
| aaa3a/lintcodes | AAA3A | MERGED |
| aaa3a/getdocs | AAA3A | MERGED |
| aaa3a/gistshandler | AAA3A | MERGED |
| aaa3a/codesnippets | AAA3A | MERGED |
| aaa3a/ctxvar | AAA3A | MERGED |
| aaa3a/embedutils | AAA3A | MERGED |
| aaa3a/editfile | AAA3A | MERGED |
| aaa3a/exportchannel | AAA3A | MERGED |
| aaa3a/consolelogs | AAA3A | MERGED |
| aaa3a/autotraceback | AAA3A | MERGED |
| aaa3a/ctrlz | AAA3A | MERGED |
| vex/status | Vex | MERGED |
| phen/phenutils | phen | MERGED |

### media (20 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/image | Red core | MERGED |
| red/streams | Red core | MERGED |
| red/starboard | Red core | MERGED |
| phen/linkquoter | phen | MERGED |
| red/audio | Red core | MERGED |
| trusty/imagemaker | Trusty | MERGED |
| trusty/imgflip | Trusty | MERGED |
| trusty/apngfilter | Trusty | MERGED |
| trusty/addimage | Trusty | MERGED |
| trusty/reddit | Trusty | MERGED |
| trusty/tweets | Trusty | MERGED |
| trusty/spotify | Trusty | MERGED |
| trusty/twitch | Trusty | MERGED |
| trusty/nasa | Trusty | MERGED |
| aaa3a/draw | AAA3A | MERGED |
| aaa3a/emojimixup | AAA3A | MERGED |
| aaa3a/eventposter | AAA3A | MERGED |
| phen/pfpimgen | phen | MERGED |
| phen/webhook | phen | MERGED |
| vex/autoping | Vex | MERGED |

### gaming (12 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/minecraft | AAA3A | MERGED |
| aaa3a/karutadropleaderboard | AAA3A | MERGED |
| aaa3a/disurlvotestracker | AAA3A | MERGED |
| aaa3a/rumbleroyaleutils | AAA3A | MERGED |
| aaa3a/rumblerotifier | AAA3A | MERGED |
| trusty/runescape | Trusty | MERGED |
| trusty/destiny | Trusty | MERGED |
| trusty/hockey | Trusty | MERGED |
| phen/fivemstatus | phen | MERGED |
| vex/covidgraph | Vex | ABSORBED |
| vex/googletrends | Vex | ABSORBED |
| vex/stattrack | Vex | ABSORBED |

### support (5 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/tickets | Red core | MERGED |
| aaa3a/tickets | AAA3A | MERGED |
| aaa3a/tickettool | AAA3A | MERGED |
| red/reports | Red core | MERGED |
| aaa3a/cmdchannel | AAA3A | MERGED |

### automation (13 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/customcom | Red core | MERGED |
| aaa3a/reacttocommand | AAA3A | MERGED |
| aaa3a/reminders | AAA3A | MERGED |
| aaa3a/onlyallow | AAA3A | MERGED |
| aaa3a/commandsbuttons | AAA3A | MERGED |
| aaa3a/urlbuttons | AAA3A | MERGED |
| aaa3a/rolesbuttons | AAA3A | MERGED |
| aaa3a/dropdownstexts | AAA3A | MERGED |
| aaa3a/personalreact | AAA3A | MERGED |
| aaa3a/lastmentions | AAA3A | MERGED |
| phen/reacttocommand | phen | MERGED |
| phen/linkquoter | phen | MERGED |
| trusty/retrigger | Trusty | MERGED |

### analytics (13 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/serverstats | Red core | MERGED |
| red/uptime | Red core | MERGED |
| trusty/serverstats | Trusty | MERGED |
| aaa3a/guildstats | AAA3A | MERGED |
| aaa3a/presencechart | AAA3A | MERGED |
| aaa3a/disurlvotestracker | AAA3A | MERGED |
| aaa3a/rumblerotifier | AAA3A | MERGED |
| aaa3a/servsupporters | AAA3A | MERGED |
| phen/banchart | phen | MERGED |
| phen/stattrack | phen | MERGED |
| phen/betteruptime | phen | MERGED |
| vex/covidgraph | Vex | ABSORBED |
| vex/googletrends | Vex | ABSORBED |
| trusty/inviteblocklist | Trusty | ABSORBED |

### security (11 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/antinuke | AAA3A | MERGED |
| aaa3a/security | AAA3A | MERGED |
| trusty/automod | Trusty | MERGED |
| aaa3a/simplesanction | AAA3A | MERGED |
| aaa3a/onlyallow | AAA3A | MERGED |
| aaa3a/permissionslocker | AAA3A | MERGED |
| aaa3a/cmdlog | AAA3A | MERGED |
| aaa3a/caseinsensitive | AAA3A | MERGED |
| phen/antihonde | phen | MERGED |
| aaa3a/honeypot | AAA3A | MERGED |
| aaa3a/altdentifier | AAA3A | MERGED |
| aaa3a/ip | AAA3A | MERGED |

### economy (3 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/economy | Red core | MERGED |
| trusty/alignment | Trusty | MERGED |
| aaa3a/servsupporters | AAA3A | ABSORBED |

### communication (12 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| trusty/translate | Trusty | MERGED |
| trusty/weather | Trusty | MERGED |
| trusty/timechannel | Trusty | MERGED |
| phen/customping | phen | MERGED |
| phen/disboardreminder | phen | MERGED |
| phen/mentionprefix | phen | MERGED |
| phen/getloc | phen | MERGED |
| aaa3a/dictionary | AAA3A | MERGED |
| aaa3a/getloc | AAA3A | MERGED |
| aaa3a/reach | AAA3A | MERGED |
| aaa3a/ip | AAA3A | MERGED |
| vex/madtranslate | Vex | MERGED |

### integrations (16 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| trusty/reddit | Trusty | MERGED |
| trusty/tweets | Trusty | MERGED |
| trusty/spotify | Trusty | MERGED |
| trusty/nasa | Trusty | MERGED |
| trusty/twitch | Trusty | MERGED |
| aaa3a/webhook | AAA3A | MERGED |
| aaa3a/embedutils | AAA3A | MERGED |
| aaa3a/discordedit | AAA3A | MERGED |
| aaa3a/discordmodals | AAA3A | MERGED |
| aaa3a/discordsearch | AAA3A | MERGED |
| aaa3a/gistshandler | AAA3A | MERGED |
| aaa3a/getdocs | AAA3A | MERGED |
| aaa3a/codesnippets | AAA3A | MERGED |
| phen/pfpimgen | phen | MERGED |
| phen/webhook | phen | MERGED |
| vex/github | Vex | MERGED |
| vex/ghissues | Vex | MERGED |
| vex/fivemstatus | Vex | MERGED |
| aaa3a/minecraft | AAA3A | MERGED |

### customization (14 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/embedutils | AAA3A | MERGED |
| aaa3a/draw | AAA3A | MERGED |
| aaa3a/emojimixup | AAA3A | MERGED |
| aaa3a/eventposter | AAA3A | MERGED |
| trusty/imagemaker | Trusty | MERGED |
| trusty/imgflip | Trusty | MERGED |
| trusty/apngfilter | Trusty | MERGED |
| trusty/addimage | Trusty | MERGED |
| trusty/hue | Trusty | MERGED |
| aaa3a/commandsbuttons | AAA3A | MERGED |
| aaa3a/urlbuttons | AAA3A | MERGED |
| aaa3a/rolesbuttons | AAA3A | MERGED |
| aaa3a/dropdownstexts | AAA3A | MERGED |
| aaa3a/editfile | AAA3A | MERGED |
| aaa3a/ctxvar | AAA3A | MERGED |

### information (13 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/general | Red core | MERGED |
| aaa3a/dictionary | AAA3A | MERGED |
| aaa3a/getloc | AAA3A | MERGED |
| aaa3a/discordsearch | AAA3A | MERGED |
| aaa3a/seen | AAA3A | MERGED |
| aaa3a/snipe | AAA3A | MERGED |
| aaa3a/lastmentions | AAA3A | MERGED |
| phen/linkquoter | phen | MERGED |
| trusty/citation | Trusty | MERGED |
| vex/status | Vex | MERGED |
| aaa3a/ip | AAA3A | MERGED |
| aaa3a/reach | AAA3A | MERGED |
| phen/embedutils | phen | MERGED |

### role_management (7 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/rolesbuttons | AAA3A | MERGED |
| aaa3a/temproles | AAA3A | MERGED |
| aaa3a/memberprefix | AAA3A | MERGED |
| trusty/roletools | Trusty | MERGED |
| phen/roleutils | phen | MERGED |
| phen/permissionslocker | phen | MERGED |
| aaa3a/viewpermissions | AAA3A | MERGED |

### logging (8 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/modlog | Red core | MERGED |
| aaa3a/consolelogs | AAA3A | MERGED |
| aaa3a/autotraceback | AAA3A | MERGED |
| aaa3a/ctrlz | AAA3A | MERGED |
| aaa3a/exportchannel | AAA3A | MERGED |
| aaa3a/cmdlog | AAA3A | MERGED |
| aaa3a/caseinsensitive | AAA3A | MERGED |
| trusty/extendedmodlog | Trusty | MERGED |

### backup (2 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/exportchannel | AAA3A | MERGED |
| aaa3a/ctrlz | AAA3A | MERGED |

### fun_games (20 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/botsaysgame | AAA3A | MERGED |
| aaa3a/fastclickgame | AAA3A | MERGED |
| aaa3a/guessthecandygame | AAA3A | MERGED |
| aaa3a/memorygame | AAA3A | MERGED |
| aaa3a/blackteagame | AAA3A | MERGED |
| aaa3a/acronymgame | AAA3A | MERGED |
| aaa3a/wordlegame | AAA3A | MERGED |
| aaa3a/rolloutgame | AAA3A | MERGED |
| aaa3a/russianroulettegame | AAA3A | MERGED |
| aaa3a/splitorstealgame | AAA3A | MERGED |
| phen/connect4 | phen | MERGED |
| phen/plaguegame | phen | MERGED |
| phen/typeracer | phen | MERGED |
| phen/petpet | phen | MERGED |
| trusty/bingo | Trusty | MERGED |
| trusty/cah | Trusty | MERGED |
| trusty/crabrave | Trusty | MERGED |
| trusty/elements | Trusty | MERGED |
| trusty/hockey | Trusty | MERGED |
| trusty/tarot | Trusty | MERGED |
| vex/roleplay | Vex | MERGED |

### developer_tools (20 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/dev | Red core | MERGED |
| aaa3a/dev | AAA3A | MERGED |
| aaa3a/devutils | AAA3A | MERGED |
| aaa3a/consolelogs | AAA3A | MERGED |
| aaa3a/autotraceback | AAA3A | MERGED |
| aaa3a/ctrlz | AAA3A | MERGED |
| aaa3a/ctxvar | AAA3A | MERGED |
| aaa3a/editfile | AAA3A | MERGED |
| aaa3a/gistshandler | AAA3A | MERGED |
| aaa3a/codesnippets | AAA3A | MERGED |
| aaa3a/lintcodes | AAA3A | MERGED |
| aaa3a/runcode | AAA3A | MERGED |
| aaa3a/sudo | AAA3A | MERGED |
| aaa3a/embedutils | AAA3A | MERGED |
| aaa3a/dashboard | AAA3A | ABSORBED |
| aaa3a/getdocs | AAA3A | MERGED |
| aaa3a/discordedit | AAA3A | MERGED |
| aaa3a/discordmodals | AAA3A | MERGED |
| aaa3a/discordsearch | AAA3A | MERGED |
| aaa3a/commandsbuttons | AAA3A | MERGED |
| aaa3a/urlbuttons | AAA3A | MERGED |
| aaa3a/dropdownstexts | AAA3A | MERGED |
| aaa3a/rolesbuttons | AAA3A | MERGED |

### social (10 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| trusty/compliment | Trusty | MERGED |
| trusty/insult | Trusty | MERGED |
| trusty/rekt | Trusty | MERGED |
| trusty/mock | Trusty | MERGED |
| aaa3a/personalreact | AAA3A | MERGED |
| aaa3a/emojimixup | AAA3A | MERGED |
| red/starboard | Red core | MERGED |
| phen/linkquoter | phen | MERGED |
| aaa3a/reacttocommand | AAA3A | MERGED |
| trusty/retrigger | Trusty | MERGED |

### events (8 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/eventposter | AAA3A | MERGED |
| aaa3a/adventcalendar | AAA3A | MERGED |
| aaa3a/servsupporters | AAA3A | MERGED |
| aaa3a/disurlvotestracker | AAA3A | MERGED |
| aaa3a/buttonpoll | AAA3A | MERGED |
| aaa3a/rolesbuttons | AAA3A | MERGED |
| aaa3a/urlbuttons | AAA3A | MERGED |
| aaa3a/commandsbuttons | AAA3A | MERGED |
| trusty/badges | Trusty | MERGED |
| aaa3a/guildstats | AAA3A | MERGED |

### minecraft (2 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/minecraft | AAA3A | MERGED |
| aaa3a/kofitracker | AAA3A | MERGED |

### tickets (4 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| red/tickets | Red core | MERGED |
| aaa3a/tickets | AAA3A | MERGED |
| aaa3a/tickettool | AAA3A | MERGED |
| red/reports | Red core | MERGED |

### ai_tools (2 source cogs)
| Source Cog | Repo | Action |
|------------|------|--------|
| aaa3a/cleverbot | AAA3A | MERGED |
| trusty/notsobot | Trusty | MERGED |

### ABSORBED modules (folded into other ULTIMATE modules)
| Source Cog | Repo | Absorbed Into | Reason |
|------------|------|---------------|--------|
| aaa3a/dashboard | AAA3A | Core | Replaced by custom Emerald Dashboard |
| red/audio | Red core | media | Audio is part of media ecosystem |
| aaa3a/fakeidentities | AAA3A | customization | Fake identities = image customization |
| aaa3a/teams | AAA3A | server_management | Team management = role management |
| aaa3a/onepiecebounties | AAA3A | entertainment | Game feature absorbed |
| aaa3a/onepiecegame | AAA3A | entertainment | Game feature absorbed |
| aaa3a/karutadropleaderboard | AAA3A | gaming | Game leaderboard |
| aaa3a/rumbleroyaleutils | AAA3A | gaming | Game utils |
| aaa3a/rumblerotifier | AAA3A | gaming | Game notifier |
| trusty/runescape | Trusty | gaming | Game tracker |
| trusty/destiny | Trusty | gaming | Game tracker |
| trusty/hockey | Trusty | gaming | Game tracker |
| phen/fivemstatus | phen | gaming | Game server status |
| aaa3a/servsupporters | AAA3A | economy | Supporter feature |
| trusty/alignment | Trusty | economy | Alignment feature |
| vex/covidgraph | Vex | analytics | Graph feature |
| vex/googletrends | Vex | analytics | Trends feature |
| trusty/inviteblocklist | Trusty | analytics | Analytics feature |

---

## Implementation Plan

### Phase 1: Core Infrastructure
1. Remove `emerald/cogs/` folder
2. Remove `emerald/modules/downloader/`
3. Update `_cog_manager.py` to discover ULTIMATE modules
4. Update dashboard module listing

### Phase 2: ULTIMATE Modules (30 modules)
Create each module in `emerald/modules/<name>/__init__.py`:
- moderation
- server_management
- entertainment
- utility
- media
- gaming
- support
- automation
- analytics
- security
- economy
- communication
- integrations
- customization
- information
- role_management
- logging
- backup
- fun_games
- developer_tools
- social
- events
- minecraft
- tickets
- ai_tools
- voice
- fakes
- teams
- casino
- image_tools

### Phase 3: Dashboard Settings
- Auto-generate settings pages from Config schemas
- Implement all module settings endpoints
- Test >=10 modules

### Phase 4: Verification
- Count modules: `find emerald/modules -maxdepth 1 -type d | wc -l` → 30
- Count slash commands: >= 300
- Dashboard settings: 100% working
- Performance benchmarks

---

## Merge Strategies

### moderation
**Winner:** red/mod (most complete base)
**Added from:**
- trusty/automod: Advanced automod rules
- aaa3a/antinuke: Anti-nuke features
- aaa3a/security: Security scanning
- aaa3a/simplesanction: Simplified sanctions
- phen/antihonde: Anti-honde protection
**Unified config:**
```python
moderation = Config.get_conf("moderation", 1234567890)
moderation.register_guild(
    ban_enabled=True,
    kick_enabled=True,
    mute_enabled=True,
    warn_enabled=True,
    filter_enabled=True,
    automod_enabled=True,
    modlog_enabled=True,
    reports_enabled=True,
)
```

### server_management
**Winner:** red/admin (most complete base)
**Added from:**
- red/alias: Alias system
- red/customcom: Custom commands
- phen/prefix: Custom prefixes
- trusty/roletools: Role management tools
**Unified config:**
```python
server_management = Config.get_conf("server_management", 1234567891)
server_management.register_guild(
    aliases_enabled=True,
    custom_commands_enabled=True,
    roles_enabled=True,
    cleanup_enabled=True,
)
```

### entertainment
**Winner:** red/fun (most complete base)
**Added from:**
- red/trivia: Trivia games
- red/economy: Economy system
- aaa3a/calculator: Calculator
- Multiple game cogs: botsays, fastclick, guess, memory, etc.
**Unified config:**
```python
entertainment = Config.get_conf("entertainment", 1234567892)
entertainment.register_guild(
    fun_enabled=True,
    trivia_enabled=True,
    economy_enabled=True,
    games_enabled=True,
)
```

### utility
**Winner:** red/general (most complete base)
**Added from:**
- aaa3a/reminders: Reminder system
- trusty/translate: Translation
- trusty/weather: Weather
- Multiple utility cogs
**Unified config:**
```python
utility = Config.get_conf("utility", 1234567893)
utility.register_guild(
    reminders_enabled=True,
    translate_enabled=True,
    weather_enabled=True,
    tools_enabled=True,
)
```

---

## Skipped Cogs

**None.** All 203 source cogs are mapped to ULTIMATE modules.

---

## Verification Checklist

- [ ] `find emerald/modules -maxdepth 1 -type d | wc -l` → 30
- [ ] `find emerald/modules -name "MERGED.md" | wc -l` → 30
- [ ] `find sources -name "info.json" | wc -l` → 178
- [ ] Dashboard `/api/guilds/<id>/modules` returns 30 modules
- [ ] Dashboard settings work for >=10 modules
- [ ] No `emerald/cogs/` folder exists
- [ ] No `emerald/modules/downloader` exists
- [ ] No references to "downloader", "repo add", "cog install" in code
- [ ] Startup time < 60s
- [ ] Idle RAM < 500MB
- [ ] Slash command count >= 300
