# DECISIONS.md - Architectural Decisions

**Version:** 3.5.0
**Last Updated:** 2026-08-29

---

## Decision 6: Runtime Data Cleanup & Rename (cogs → modules)

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** The `emerald_data/cogs/` folder contained:
1. Orphan data folders from old Red cogs that no longer exist
2. A legacy folder name "cogs" that doesn't match the new "modules" terminology

**Decision:** Clean up orphans and rename `cogs/` to `modules/`.

### Phase 1: Orphan Audit & Cleanup

**Classification Results:**

| Folder | Status | Reason |
|--------|--------|--------|
| Admin | KEPT | Active Cog class: `Admin` |
| Alias | KEPT | Active Cog class: `Alias` |
| AutoMod | KEPT | Active Cog class: `AutoMod` |
| Calculator | KEPT | Active Cog class: `Calculator` |
| Cleanup | KEPT | Active Cog class: `Cleanup` |
| ConsoleLogs | KEPT | Active Cog class: `ConsoleLogs` |
| CustomCommands | KEPT | Active Cog class: `CustomCommands` |
| Economy | KEPT | Active Cog class: `Economy` |
| EmbedUtils | KEPT | Active Cog class: `EmbedUtils` |
| ExtendedModLog | KEPT | Active Cog class: `ExtendedModLog` |
| Filter | KEPT | Active Cog class: `Filter` |
| Image | KEPT | Active Cog class: `Image` |
| Minecraft | KEPT | Active Cog class: `Minecraft` |
| ModLog | KEPT | Active Cog class: `ModLog` |
| Mutes | KEPT | Active Cog class: `Mutes` |
| Permissions | KEPT | Active Cog class: `Permissions` |
| Reminders | KEPT | Active Cog class: `Reminders` |
| Reports | KEPT | Active Cog class: `Reports` |
| RolesButtons | KEPT | Active Cog class: `RolesButtons` |
| SimpleSanction | KEPT | Active Cog class: `SimpleSanction` |
| Snipe | KEPT | Active Cog class: `Snipe` |
| Starboard | KEPT | Active Cog class: `Starboard` |
| Streams | KEPT | Active Cog class: `Streams` |
| Teams | KEPT | Active Cog class: `Teams` |
| Tickets | KEPT | Active Cog class: `Tickets` |
| Trivia | KEPT | Active Cog class: `Trivia` |
| Warnings | KEPT | Active Cog class: `Warnings` |
| WordleGame | KEPT | Active Cog class: `WordleGame` |
| AAA3A_utils | DELETED | Orphan (utility library, not a cog) |
| Audio | DELETED | Orphan (no Audio cog class) |
| Bank | DELETED | Orphan (no Bank cog class) |
| CogManager | DELETED | Orphan (no CogManager cog class) |
| Dashboard | DELETED | Orphan (no Dashboard cog class) |
| Downloader | DELETED | Orphan (no Downloader cog class) |
| Lock | DELETED | Orphan (no Lock cog class) |
| Mod | DELETED | Orphan (no Mod cog class) |
| RepoManager | DELETED | Orphan (no RepoManager cog class) |
| RoleUtils | DELETED | Orphan (no RoleUtils cog class) |
| SharedCog | DELETED | Orphan (no SharedCog cog class) |
| SlashTags | DELETED | Orphan (no SlashTags cog class) |
| Welcome | DELETED | Orphan (no Welcome cog class) |

### Phase 2: Rename cogs → modules

**Code Changes:**
| File | Change |
|------|--------|
| `emerald/core/data_manager.py:35` | `COG_PATH_APPEND`: `"cogs"` → `"modules"` |
| `~/.config/emerald-bot/config.json` | `COG_PATH_APPEND`: `"cogs"` → `"modules"` |

**Folder Rename:**
```
mv emerald_data/cogs emerald_data/modules
```

### Phase 3: Verification

```
Data loading:              PASS
Module data path:          emerald_data/modules/
Module data folders:       28
Spot-check (Admin):        PASS
Spot-check (Starboard):    PASS
Spot-check (WordleGame):   PASS
Orphan folders remaining:  0
```

**Rationale:**
- Orphan folders are from old Red cogs that no longer exist in the new Emerald modules
- The "modules" name aligns with the new terminology (46 guild modules)
- All active module data is preserved

**Consequences:**
- Clean data directory with only active module modules
- Consistent naming: modules/ for module data, core/ for core data
- No data loss for active modules

---

## Decision 5: Red Data Migration to Emerald

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** The project had a `red_data/` folder containing runtime data from the old Red instance. This was a rebranding gap - the data should be under `emerald_data/` to match the new "emerald" instance name.

**Decision:** Migrate all data from `red_data/` to `emerald_data/` and update configuration.

**Changes Made:**
| File | Change |
|------|--------|
| `main.py` | Updated `BASE` from hardcoded `/home/container` to `os.path.dirname(os.path.abspath(__file__))` |
| `config.json` | Updated `DATA_PATH` to point to project-local `emerald_data/` |
| `red_data/` | Migrated to `emerald_data/` then deleted |

**Migration Steps:**
1. Created `emerald_data/` in project root
2. Copied `red_data/cogs/` → `emerald_data/cogs/` (41 cog data folders)
3. Copied `red_data/core/` → `emerald_data/core/` (logs, settings.json)
4. Updated `~/.config/emerald-bot/config.json` with new DATA_PATH
5. Deleted old `red_data/` folder

**Verification:**
```
Instance name: emerald
Data path: /home/samplecraft/Documents/Github/Emerald-Bot/emerald_data
Data loading: PASS
Cog data folders: 41
Core data: logs, settings.json
```

**Rationale:**
- The "emerald" instance name aligns with the rebranded bot name
- `emerald_data/` in project root keeps data local and portable
- All existing settings preserved (cogs/, core/settings.json, core/logs/)

**Consequences:**
- No data loss - all cog configurations migrated
- Bot can now read migrated data with `python main.py`
- Clean rebranding from Red to Emerald complete

---

## Decision 1: System Code Migration to Core

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** System infrastructure code was scattered across module folders, violating the "ZERO system modules" target.

**Decision:** Move all system code to `emerald/core/`.

**Modules Moved:**
| Module | Reason | New Location |
|--------|--------|--------------|
| `guildmodules` | Guild module management is infrastructure, not user-facing | `emerald/core/guildmodules/` |
| `locales` | i18n translation files are infrastructure | `emerald/core/locales/` (merged) |

**Rationale:**
- `guildmodules` provides the guild module toggle system (enable/disable/list). This is infrastructure that keeps the bot's per-guild module system working.
- `locales` contains .po translation files used by the i18n engine. This is infrastructure, not user-facing functionality.
- Both modules are NOT per-guild, NOT toggleable by users, and exist ONLY as extension points.

**Consequences:**
- Module count reduced from 48 to 46
- Zero system module folders remain
- All 46 remaining modules are user-facing guild modules

---

## Decision 2: Umbrella Module Deduplication

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** Features were duplicated across umbrella modules (moderation, entertainment, utility) and fine-grained modules (mod, fun, general, etc.).

**Decision:** Move features from umbrella modules to fine-grained modules. Umbrella names remain ONLY as dashboard UI category labels.

**Feature Migrations:**
| From | To | Features |
|------|-----|----------|
| moderation | mod | ban, kick, slowmode, tempban, voiceban, voicekick |
| moderation | mutes | tempmute |
| moderation | warnings | warnings |
| moderation | filter | filter |
| moderation | security | antihonde |
| entertainment | fun | fun |
| entertainment | trivia | trivia |
| entertainment | calculator | calculator |
| utility | general | general |
| utility | misc | misc |
| utility | reminders | reminders |

**Rationale:**
- Each feature should exist in exactly one module
- Fine-grained modules are the actual code locations
- Umbrella modules serve as dashboard UI categories for grouping related modules

**Consequences:**
- Zero features listed twice
- Dashboard UI categories remain for user convenience
- Fine-grained modules are the source of truth

---

## Decision 3: Empty Module Documentation

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** 26 module sections in FEATURE_OWNERSHIP.md were empty (header only, no features).

**Decision:** Audit each module folder, extract actual commands, and document real features.

**Modules Documented:**
| Module | Features Documented |
|--------|---------------------|
| admin | addrole, removerole, editrole, announce, announceset |
| alias | alias, global_, add_alias, edit_alias, delete_alias |
| aliases | aliases, aliasesinfo |
| calculator | calculate |
| cleanup | cleanup, text, user, after, before, between, messages, cleanup_bot, cleanup_self, cleanup_duplicates, cleanupset |
| customcom | customcom, cc_raw, cc_search, cc_create, cc_create_random, cc_create_simple, cc_cooldown, cc_delete, cc_edit, cc_list |
| filter | filter, filterset, filter_default_name, filter_ban, filter_add, filter_remove, filter_names, filter_channel |
| fun | vowelreplace, textflip, regional, space, oof, react |
| general | choose, roll, flip, rps, 8ball, stopwatch, lmgtfy, hug, serverinfo |
| image | imgur_search, imgur_subreddit, imgurcreds, gif, gifr, giphycreds |
| misc | beautify, minify, forcemention, rumblenotifier |
| mod | ban, kick, slowmode, tempban, voiceban, voicekick, massban, softban, unban, modset, mentionspam, deleterepeats, reinvite, requirereason, defaultdays, defaultduration, tracknicknames, trackallnames |
| modlog | case, casesfor, listcases, reason |
| mutes | mute, tempmute, voicemute, voiceunmute, unmute, mutechannel, unmutechannel, muteset |
| permissions | permissions, permissions_acl, permissions_addglobalrule, permissions_addguildrule, permissions_removeglobalrule, permissions_removeguildrule, permissions_setdefaultguildrule, permissions_setdefaultglobalrule, permissions_clearglobalrules |
| reacttocommand | reacttocommand, add, remove, clear, purge |
| reminders | remindme, remind, reminder, fifo, say, timetips, timezone, list, remove, edit, text, expires |
| reports | report, reportset, reportset_output, reportset_toggle, report_cleanup, response |
| serverstats | avatar, emoji, botstats, channeledit, channel_name, channel_position, channel_sync, channel_nsfw, channel_topic, channel_bitrate, channel_userlimit, edit_channel_perms |
| streams | twitchstream, youtubestream, picarto, kickstream |
| tags | invoketag, tags, tag, tag_add, tag_pastebin, tag_alias, tag_unalias, tag_edit, tag_append |
| translate | translate, translateset, translate_settings, translate_stats, blacklist, whitelist, react, multiple, timeout, flag |
| trivia | trivia, triviaset, triviaset_max_score, triviaset_timelimit, triviaset_stopafter, triviaset_allowoverride, triviaset_use_spoilers, triviaset_bot_plays, triviaset_reveal_answer, triviaset_payout_multiplier, triviaset_custom, custom_trivia_list |
| uptime | uptimeresponderinfo, uptimeresponderport |
| warnings | warn, warningset, allowcustomreasons, senddm, showmoderator, warnchannel, usewarnchannel, sendtodms, warnaction, action_add, action_del, warnreason, reason_create, reason_del, reasonlist |

**Rationale:**
- Empty folders are NOT errors - they are legitimate Guild Modules that were never documented
- Each module contains real code that must be documented
- Deleting modules because they look empty in docs would lose real functionality

**Consequences:**
- Zero empty '###' sections remain
- All 46 modules have documented features
- FEATURE_OWNERSHIP.md is complete and accurate

---

## Decision 4: Module Classification

**Date:** 2026-08-29
**Status:** IMPLEMENTED

**Problem:** Modules needed classification as Guild Module, System Code, or Truly Empty.

**Decision:** Audit each folder for command code and classify accordingly.

**Classification Results:**
| Classification | Count | Action |
|----------------|-------|--------|
| Guild Module (has command code) | 46 | Keep, document features |
| System Code (only infrastructure) | 2 | Move to emerald/core/ |
| Truly Empty (only __init__.py) | 0 | Delete |

**Rationale:**
- Guild modules have user-facing commands
- System code is infrastructure without user commands
- Truly empty folders have no code at all

**Consequences:**
- 46 guild modules remain
- 2 system modules moved to core
- 0 truly empty folders to delete

---

*Erstellt am: 2026-08-29*
*Version: 3.5.0*
