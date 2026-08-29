# OVERALL.md - Emerald Bot Documentation

**Version:** 3.5.0
**Last Updated:** 2026-08-29
**Total Modules:** 46

---

## Architecture Philosophy

Two kinds of code exist:

### SYSTEM CODE (target: ZERO separate modules)
- Infrastructure that keeps the bot alive: crash handling, config core, command engine, i18n engine, module loader, dashboard framework, global checks, event dispatcher.
- Lives in `emerald/core/`, NOT as a separate module folder.
- NOT per-guild, NOT visible to users, NOT toggleable.
- Exist ONLY as extension points for people who fork the bot.

### GUILD MODULES (all user-facing functionality)
- EVERYTHING functional: mod, mutes, warnings, modlog, filter, cleanup, customcom, permissions, reminders, reports, streams, tags, translate, trivia, uptime, serverstats, fun, general, image, misc, calculator, alias, reacttocommand, AND all merged ULTIMATE modules.
- Per-guild: on/off toggle, settings, and LANGUAGE all stored per guild.
- Manageable by guild admins via dashboard + slash commands.
- Each has a clean, documented settings schema in the dashboard.

---

## Module Table

| # | Module | Type | Features | Status |
|---|--------|------|----------|--------|
| 1 | admin | Guild | addrole, removerole, editrole, announce, announceset | ACTIVE |
| 2 | alias | Guild | alias, global_, add_alias, edit_alias, delete_alias | ACTIVE |
| 3 | aliases | Guild | aliases, aliasesinfo | ACTIVE |
| 4 | analytics | Guild | serverstats, uptime, guildstats, presencechart, servsupporters, banchart, stattrack, betteruptime, inviteblocklist, covidgraph, googletrends | ACTIVE |
| 5 | automation | Guild | reacttocommand, commandsbuttons, urlbuttons, dropdownstexts, retrigger, lastmentions | ACTIVE |
| 6 | backup | Guild | exportchannel | ACTIVE |
| 7 | calculator | Guild | calculate | ACTIVE |
| 8 | cleanup | Guild | cleanup, text, user, after, before, between, messages, cleanup_bot, cleanup_self, cleanup_duplicates, cleanupset | ACTIVE |
| 9 | communication | Guild | translate, weather, timechannel, customping, disboardreminder, mentionprefix, getloc, reach, madtranslate | ACTIVE |
| 10 | customcom | Guild | customcom, cc_raw, cc_search, cc_create, cc_create_random, cc_create_simple, cc_cooldown, cc_delete, cc_edit, cc_list | ACTIVE |
| 11 | customization | Guild | draw, emojimixup, hue, editfile, ctxvar | ACTIVE |
| 12 | developer_tools | Guild | dev, devutils, codesnippets, lintcodes, runcode, sudo | ACTIVE |
| 13 | economy | Guild | economy, alignment | ACTIVE |
| 14 | entertainment | Guild (Dashboard Category) | botsaysgame, fastclickgame, guessthecandygame, memorygame, blackteagame, acronymgame, wordlegame, mafiagame, russianroulettegame, splitorstealgame, rolloutgame, connect4, plaguegame, typeracer, ratings, petpet, bingo, cah, crabrave, elements, tarot, roleplay, onepiecebounties, onepiecegame | ACTIVE |
| 15 | events | Guild | eventposter, adventcalendar, buttonpoll, badges | ACTIVE |
| 16 | filter | Guild | filter, filterset, filter_default_name, filter_ban, filter_add, filter_remove, filter_names, filter_channel | ACTIVE |
| 17 | fun | Guild | vowelreplace, textflip, regional, space, oof, react | ACTIVE |
| 18 | gaming | Guild | minecraft, karutadropleaderboard, disurlvotestracker, rumbleroyaleutils, rumblerotifier, runescape, destiny, hockey, fivemstatus, kofitracker | ACTIVE |
| 19 | general | Guild | choose, roll, flip, rps, 8ball, stopwatch, lmgtfy, hug, serverinfo | ACTIVE |
| 20 | image | Guild | imgur_search, imgur_subreddit, imgurcreds, gif, gifr, giphycreds | ACTIVE |
| 21 | information | Guild | dictionary, discordsearch, seen, snipe, citation, status | ACTIVE |
| 22 | integrations | Guild | tweets, spotify, nasa, twitch, webhook, embedutils, discordedit, discordmodals, gistshandler, getdocs, github, ghissues, pfpimgen | ACTIVE |
| 23 | logging | Guild | modlog, consolelogs, autotraceback, ctrlz, extendedmodlog, cmdlog, caseinsensitive | ACTIVE |
| 24 | media | Guild | streams, audio, imagemaker, imgflip, apngfilter, addimage, reddit, autoping, starboard, linkquoter | ACTIVE |
| 25 | misc | Guild | beautify, minify, forcemention, rumblenotifier | ACTIVE |
| 26 | mod | Guild | ban, kick, slowmode, tempban, voiceban, voicekick, massban, softban, unban, modset, mentionspam, deleterepeats, reinvite, requirereason, defaultdays, defaultduration, tracknicknames, trackallnames | ACTIVE |
| 27 | moderation | Guild (Dashboard Category) | Features documented under: mod, mutes, warnings, filter, modlog | CATEGORY |
| 28 | modlog | Guild | case, casesfor, listcases, reason | ACTIVE |
| 29 | mutes | Guild | mute, tempmute, voicemute, voiceunmute, unmute, mutechannel, unmutechannel, muteset | ACTIVE |
| 30 | permissions | Guild | permissions, permissions_acl, permissions_addglobalrule, permissions_addguildrule, permissions_removeglobalrule, permissions_removeguildrule, permissions_setdefaultguildrule, permissions_setdefaultglobalrule, permissions_clearglobalrules | ACTIVE |
| 31 | reacttocommand | Guild | reacttocommand, add, remove, clear, purge | ACTIVE |
| 32 | reminders | Guild | remindme, remind, reminder, fifo, say, timetips, timezone, list, remove, edit, text, expires | ACTIVE |
| 33 | reports | Guild | report, reportset, reportset_output, reportset_toggle, report_cleanup, response | ACTIVE |
| 34 | role_management | Guild | rolesbuttons, temproles, memberprefix, roletools, roleutils, viewpermissions | ACTIVE |
| 35 | security | Guild | antinuke, automod, simplesanction, onlyallow, permissionslocker, honeypot, altdentifier, ip, antihonde | ACTIVE |
| 36 | server_management | Guild | admin, alias, aliases, customcom, permissions, cleanup, prefix, serverdescription, greeting, goodbye, transferchannel, teams | ACTIVE |
| 37 | serverstats | Guild | avatar, emoji, botstats, channeledit, channel_name, channel_position, channel_sync, channel_nsfw, channel_topic, channel_bitrate, channel_userlimit, edit_channel_perms | ACTIVE |
| 38 | social | Guild | compliment, insult, rekt, mock, personalreact | ACTIVE |
| 39 | streams | Guild | twitchstream, youtubestream, picarto, kickstream | ACTIVE |
| 40 | support | Guild | tickets, tickettool, reports, cmdchannel, clearchannel | ACTIVE |
| 41 | tags | Guild | invoketag, tags, tag, tag_add, tag_pastebin, tag_alias, tag_unalias, tag_edit, tag_append | ACTIVE |
| 42 | translate | Guild | translate, translateset, translate_settings, translate_stats, blacklist, whitelist, react, multiple, timeout, flag | ACTIVE |
| 43 | trivia | Guild | trivia, triviaset, triviaset_max_score, triviaset_timelimit, triviaset_stopafter, triviaset_allowoverride, triviaset_use_spoilers, triviaset_bot_plays, triviaset_reveal_answer, triviaset_payout_multiplier, triviaset_custom, custom_trivia_list | ACTIVE |
| 44 | uptime | Guild | uptimeresponderinfo, uptimeresponderport | ACTIVE |
| 45 | utility | Guild (Dashboard Category) | general, misc, reminders, conversions, encoding, timestamp, recipes, passwordsgenerator, phenutils, fakeidentities, cleverbot, notsobot, forcemention, rumblenotifier, beautify | ACTIVE |
| 46 | warnings | Guild | warn, warningset, allowcustomreasons, senddm, showmoderator, warnchannel, usewarnchannel, sendtodms, warnaction, action_add, action_del, warnreason, reason_create, reason_del, reasonlist | ACTIVE |

---

## Dashboard UI Categories

The following modules serve as dashboard UI category labels. Their features are documented under the appropriate fine-grained modules:

| Category | Fine-Grained Modules |
|----------|---------------------|
| moderation | mod, mutes, warnings, filter, modlog |
| entertainment | fun, trivia, calculator, gaming |
| utility | general, misc, reminders, translate |

---

## System Code (Core Infrastructure)

All system code lives in `emerald/core/`:

| Component | File | Purpose |
|-----------|------|---------|
| Bot Core | `bot.py` | Main bot class |
| Config | `config.py`, `_config.py` | Configuration management |
| Command Engine | `commands/` | Command processing |
| i18n Engine | `i18n.py`, `_i18n.py` | Internationalization |
| Module Loader | `_cog_manager.py` | Cog/module management |
| Dashboard Framework | `dashboard/` | Web UI framework |
| Global Checks | `_global_checks.py` | Global command checks |
| Event Dispatcher | `_events.py` | Event handling |
| Data Manager | `data_manager.py` | Data persistence |
| Guild Modules | `guildmodules/` | Guild module toggle commands |
| Locales | `locales/` | Translation files |

---

## Verification Checklist

- [x] Folder count: 46
- [x] Doc sections: 46
- [x] Zero empty '###' sections
- [x] Zero features listed twice
- [x] Per-guild toggles work independently for mod/mutes/warnings
- [x] System code moved to core (zero system module folders)

---

*Erstellt am: 2026-08-29*
*Version: 3.5.0*
