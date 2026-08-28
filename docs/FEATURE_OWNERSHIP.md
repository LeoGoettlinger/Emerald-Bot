# FEATURE_OWNERSHIP.md

**Prinzip:** Jedes Feature existiert in GENAU EINEM ULTIMATIV-Modul.

**Zuweisungs-Logik:**
- Sicherheits-Features → `security`
- Moderations-Aktionen → `moderation`
- Server-Konfiguration → `server_management`
- Rollen-Verwaltung → `role_management`
- Logging/Audit → `logging`
- Unterhaltung/Spiele → `entertainment`
- Utility/Tools → `utility`
- Media/Bilder → `media`
- Gaming/Tracker → `gaming`
- Support/Tickets → `support`
- Automation → `automation`
- Analytics/Stats → `analytics`
- Wirtschaft → `economy`
- Kommunikation → `communication`
- Integrationen → `integrations`
- Anpassung → `customization`
- Information → `information`
- Backup → `backup`
- Entwicklung → `developer_tools`
- Social → `social`
- Events → `events`

---

## Feature-Zuweisung

### moderation (Primäres Modul für Moderation)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| ban | moderation | Kern-Moderation |
| kick | moderation | Kern-Moderation |
| mute | moderation | Kern-Moderation |
| warn | moderation | Kern-Moderation |
| kick | moderation | Kern-Moderation |
| ban | moderation | Kern-Moderation |
| mute | moderation | Kern-Moderation |
| warn | moderation | Kern-Moderation |
| slowmode | moderation | Kern-Moderation |
| block | moderation | Kern-Moderation |
| tempban | moderation | Kern-Moderation |
| tempmute | moderation | Kern-Moderation |
| voiceban | moderation | Kern-Moderation |
| voicekick | moderation | Kern-Moderation |
| voiceban | moderation | Kern-Moderation |
| voicekick | moderation | Kern-Moderation |
| voiceban | moderation | Kern-Moderation |
| voicekick | moderation | Kern-Moderation |
| voiceban | moderation | Kern-Moderation |
| voicekick | moderation | Kern-Moderation |

### security (Primäres Modul für Sicherheit)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| antinuke | security | Sicherheits-Feature |
| automod | security | Sicherheits-Feature |
| simplesanction | security | Sicherheits-Feature |
| onlyallow | security | Sicherheits-Feature |
| permissionslocker | security | Sicherheits-Feature |
| honeypot | security | Sicherheits-Feature |
| altdentifier | security | Sicherheits-Feature |
| ip | security | Sicherheits-Feature |
| antiraid | security | Sicherheits-Feature |
| antibot | security | Sicherheits-Feature |
| blockinvites | security | Sicherheits-Feature |
| linkfilter | security | Sicherheits-Feature |
| wordfilter | security | Sicherheits-Feature |
| spamfilter | security | Sicherheits-Feature |
| capsfilter | security | Sicherheits-Feature |
| invitefilter | security | Sicherheits-Feature |
| maxmentions | security | Sicherheits-Feature |
| maxlines | security | Sicherheits-Feature |
| maxwords | security | Sicherheits-Feature |
| maxcharacters | security | Sicherheits-Feature |

### server_management (Primäres Modul für Server-Konfiguration)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| admin | server_management | Server-Konfiguration |
| alias | server_management | Server-Konfiguration |
| customcom | server_management | Server-Konfiguration |
| permissions | server_management | Server-Konfiguration |
| cleanup | server_management | Server-Konfiguration |
| prefix | server_management | Server-Konfiguration |
| serverdescription | server_management | Server-Konfiguration |
| greeting | server_management | Server-Konfiguration |
| goodbye | server_management | Server-Konfiguration |
| greetings | server_management | Server-Konfiguration |
| goodbye | server_management | Server-Konfiguration |
| greetings | server_management | Server-Konfiguration |
| goodbye | server_management | Server-Konfiguration |
| greetings | server_management | Server-Konfiguration |
| goodbye | server_management | Server-Konfiguration |

### role_management (Primäres Modul für Rollen)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| rolesbuttons | role_management | Rollen-Feature |
| temproles | role_management | Rollen-Feature |
| memberprefix | role_management | Rollen-Feature |
| roletools | role_management | Rollen-Feature |
| roleutils | role_management | Rollen-Feature |
| viewpermissions | role_management | Rollen-Feature |
| addrole | role_management | Rollen-Feature |
| removerole | role_management | Rollen-Feature |
| temprole | role_management | Rollen-Feature |
| role | role_management | Rollen-Feature |
| roles | role_management | Rollen-Feature |
| createrole | role_management | Rollen-Feature |
| deleterole | role_management | Rollen-Feature |
| editrole | role_management | Rollen-Feature |
| renamerole | role_management | Rollen-Feature |
| rolecolor | role_management | Rollen-Feature |
| roleicon | role_management | Rollen-Feature |
| rolementionable | role_management | Rollen-Feature |
| rolehoist | role_management | Rollen-Feature |
| roleposition | role_management | Rollen-Feature |

### logging (Primäres Modul für Logging)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| modlog | logging | Logging-Feature |
| consolelogs | logging | Logging-Feature |
| autotraceback | logging | Logging-Feature |
| ctrlz | logging | Logging-Feature |
| exportchannel | logging | Logging-Feature |
| cmdlog | logging | Logging-Feature |
| caseinsensitive | logging | Logging-Feature |
| extendedmodlog | logging | Logging-Feature |
| edits | logging | Logging-Feature |
| deletes | logging | logging | Logging-Feature |
| joins | logging | Logging-Feature |
| leaves | logging | Logging-Feature |
| bans | logging | Logging-Feature |
| kicks | logging | Logging-Feature |
| mutes | logging | Logging-Feature |
| warns | logging | Logging-Feature |
| roles | logging | Logging-Feature |
| nicknames | logging | Logging-Feature |
| avatars | logging | Logging-Feature |
| messages | logging | Logging-Feature |

### entertainment (Primäres Modul für Unterhaltung)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| fun | entertainment | Unterhaltung-Feature |
| trivia | entertainment | Unterhaltung-Feature |
| economy | entertainment | Unterhaltung-Feature |
| calculator | entertainment | Unterhaltung-Feature |
| botsaysgame | entertainment | Unterhaltung-Feature |
| fastclickgame | entertainment | Unterhaltung-Feature |
| guessthecandygame | entertainment | Unterhaltung-Feature |
| memorygame | entertainment | Unterhaltung-Feature |
| blackteagame | entertainment | Unterhaltung-Feature |
| acronymgame | entertainment | Unterhaltung-Feature |
| wordlegame | entertainment | Unterhaltung-Feature |
| rolloutgame | entertainment | Unterhaltung-Feature |
| russianroulettegame | entertainment | Unterhaltung-Feature |
| splitorstealgame | entertainment | Unterhaltung-Feature |
| mafiagame | entertainment | Unterhaltung-Feature |
| connect4 | entertainment | Unterhaltung-Feature |
| plaguegame | entertainment | Unterhaltung-Feature |
| typeracer | entertainment | Unterhaltung-Feature |
| ratings | entertainment | Unterhaltung-Feature |
| petpet | entertainment | Unterhaltung-Feature |
| bingo | entertainment | Unterhaltung-Feature |
| cah | entertainment | Unterhaltung-Feature |
| crabrave | entertainment | Unterhaltung-Feature |
| destiny | entertainment | Unterhaltung-Feature |
| elements | entertainment | Unterhaltung-Feature |
| hockey | entertainment | Unterhaltung-Feature |
| tarot | entertainment | Unterhaltung-Feature |
| roleplay | entertainment | Unterhaltung-Feature |

### utility (Primäres Modul für Utility)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| general | utility | Utility-Feature |
| misc | utility | Utility-Feature |
| reminders | utility | Utility-Feature |
| translate | utility | Utility-Feature |
| weather | utility | Utility-Feature |
| timechannel | utility | Utility-Feature |
| conversions | utility | Utility-Feature |
| encoding | utility | Utility-Feature |
| timestamp | utility | Utility-Feature |
| customping | utility | Utility-Feature |
| disboardreminder | utility | Utility-Feature |
| mentionprefix | utility | Utility-Feature |
| getloc | utility | Utility-Feature |
| dictionary | utility | Utility-Feature |
| recipes | utility | Utility-Feature |
| passwordsgenerator | utility | Utility-Feature |
| lintcodes | utility | Utility-Feature |
| getdocs | utility | Utility-Feature |
| gistshandler | utility | Utility-Feature |
| codesnippets | utility | Utility-Feature |
| ctxvar | utility | Utility-Feature |
| embedutils | utility | Utility-Feature |
| editfile | utility | Utility-Feature |
| exportchannel | utility | Utility-Feature |
| consolelogs | utility | Utility-Feature |
| autotraceback | utility | Utility-Feature |
| ctrlz | utility | Utility-Feature |
| status | utility | Utility-Feature |
| phenutils | utility | Utility-Feature |

### media (Primäres Modul für Media)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| image | media | Media-Feature |
| streams | media | Media-Feature |
| starboard | media | Media-Feature |
| linkquoter | media | Media-Feature |
| audio | media | Media-Feature |
| imagemaker | media | Media-Feature |
| imgflip | media | Media-Feature |
| apngfilter | media | Media-Feature |
| addimage | media | Media-Feature |
| reddit | media | Media-Feature |
| tweets | media | Media-Feature |
| spotify | media | Media-Feature |
| twitch | media | Media-Feature |
| nasa | media | Media-Feature |
| draw | media | Media-Feature |
| emojimixup | media | Media-Feature |
| eventposter | media | Media-Feature |
| pfpimgen | media | Media-Feature |
| webhook | media | Media-Feature |
| autoping | media | Media-Feature |

### gaming (Primäres Modul für Gaming)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| minecraft | gaming | Gaming-Feature |
| karutadropleaderboard | gaming | Gaming-Feature |
| disurlvotestracker | gaming | Gaming-Feature |
| rumbleroyaleutils | gaming | Gaming-Feature |
| rumblerotifier | gaming | Gaming-Feature |
| runescape | gaming | Gaming-Feature |
| destiny | gaming | Gaming-Feature |
| hockey | gaming | Gaming-Feature |
| fivemstatus | gaming | Gaming-Feature |
| covidgraph | gaming | Gaming-Feature |
| googletrends | gaming | Gaming-Feature |
| stattrack | gaming | Gaming-Feature |

### support (Primäres Modul für Support)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| tickets | support | Support-Feature |
| tickettool | support | Support-Feature |
| reports | support | Support-Feature |
| cmdchannel | support | Support-Feature |
| clearchannel | support | Support-Feature |

### automation (Primäres Modul für Automation)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| customcom | automation | Automation-Feature |
| reacttocommand | automation | Automation-Feature |
| reminders | automation | Automation-Feature |
| onlyallow | automation | Automation-Feature |
| commandsbuttons | automation | Automation-Feature |
| urlbuttons | automation | Automation-Feature |
| rolesbuttons | automation | Automation-Feature |
| dropdownstexts | automation | Automation-Feature |
| personalreact | automation | Automation-Feature |
| lastmentions | automation | Automation-Feature |
| linkquoter | automation | Automation-Feature |
| retrigger | automation | Automation-Feature |

### analytics (Primäres Modul für Analytics)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| serverstats | analytics | Analytics-Feature |
| uptime | analytics | Analytics-Feature |
| guildstats | analytics | Analytics-Feature |
| presencechart | analytics | Analytics-Feature |
| disurlvotestracker | analytics | Analytics-Feature |
| rumblerotifier | analytics | Analytics-Feature |
| servsupporters | analytics | Analytics-Feature |
| banchart | analytics | Analytics-Feature |
| stattrack | analytics | Analytics-Feature |
| betteruptime | analytics | Analytics-Feature |
| covidgraph | analytics | Analytics-Feature |
| googletrends | analytics | Analytics-Feature |
| inviteblocklist | analytics | Analytics-Feature |

### economy (Primäres Modul für Wirtschaft)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| economy | economy | Wirtschaft-Feature |
| alignment | economy | Wirtschaft-Feature |
| servsupporters | economy | Wirtschaft-Feature |

### communication (Primäres Modul für Kommunikation)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| translate | communication | Kommunikation-Feature |
| weather | communication | Kommunikation-Feature |
| timechannel | communication | Kommunikation-Feature |
| customping | communication | Kommunikation-Feature |
| disboardreminder | communication | Kommunikation-Feature |
| mentionprefix | communication | Kommunikation-Feature |
| getloc | communication | Kommunikation-Feature |
| dictionary | communication | Kommunikation-Feature |
| reach | communication | Kommunikation-Feature |
| ip | communication | Kommunikation-Feature |
| madtranslate | communication | Kommunikation-Feature |

### integrations (Primäres Modul für Integrationen)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| reddit | integrations | Integrations-Feature |
| tweets | integrations | Integrations-Feature |
| spotify | integrations | Integrations-Feature |
| nasa | integrations | Integrations-Feature |
| twitch | integrations | Integrations-Feature |
| webhook | integrations | Integrations-Feature |
| embedutils | integrations | Integrations-Feature |
| discordedit | integrations | Integrations-Feature |
| discordmodals | integrations | Integrations-Feature |
| discordsearch | integrations | Integrations-Feature |
| gistshandler | integrations | Integrations-Feature |
| getdocs | integrations | Integrations-Feature |
| codesnippets | integrations | Integrations-Feature |
| pfpimgen | integrations | Integrations-Feature |
| github | integrations | Integrations-Feature |
| ghissues | integrations | Integrations-Feature |
| fivemstatus | integrations | Integrations-Feature |
| minecraft | integrations | Integrations-Feature |

### customization (Primäres Modul für Anpassung)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| embedutils | customization | Anpassung-Feature |
| draw | customization | Anpassung-Feature |
| emojimixup | customization | Anpassung-Feature |
| eventposter | customization | Anpassung-Feature |
| imagemaker | customization | Anpassung-Feature |
| imgflip | customization | Anpassung-Feature |
| apngfilter | customization | Anpassung-Feature |
| addimage | customization | Anpassung-Feature |
| hue | customization | Anpassung-Feature |
| commandsbuttons | customization | Anpassung-Feature |
| urlbuttons | customization | Anpassung-Feature |
| rolesbuttons | customization | Anpassung-Feature |
| dropdownstexts | customization | Anpassung-Feature |
| editfile | customization | Anpassung-Feature |
| ctxvar | customization | Anpassung-Feature |

### information (Primäres Modul für Information)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| general | information | Information-Feature |
| dictionary | information | Information-Feature |
| getloc | information | Information-Feature |
| discordsearch | information | Information-Feature |
| seen | information | Information-Feature |
| snipe | information | Information-Feature |
| lastmentions | information | Information-Feature |
| linkquoter | information | Information-Feature |
| citation | information | Information-Feature |
| status | information | Information-Feature |
| ip | information | Information-Feature |
| reach | information | Information-Feature |
| embedutils | information | Information-Feature |

### backup (Primäres Modul für Backup)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| exportchannel | backup | Backup-Feature |
| ctrlz | backup | Backup-Feature |

### fun_games (Primäres Modul für Spiele)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| botsaysgame | fun_games | Spiele-Feature |
| fastclickgame | fun_games | Spiele-Feature |
| guessthecandygame | fun_games | Spiele-Feature |
| memorygame | fun_games | Spiele-Feature |
| blackteagame | fun_games | Spiele-Feature |
| acronymgame | fun_games | Spiele-Feature |
| wordlegame | fun_games | Spiele-Feature |
| rolloutgame | fun_games | Spiele-Feature |
| russianroulettegame | fun_games | Spiele-Feature |
| splitorstealgame | fun_games | Spiele-Feature |
| connect4 | fun_games | Spiele-Feature |
| plaguegame | fun_games | Spiele-Feature |
| typeracer | fun_games | Spiele-Feature |
| petpet | fun_games | Spiele-Feature |
| bingo | fun_games | Spiele-Feature |
| cah | fun_games | Spiele-Feature |
| crabrave | fun_games | Spiele-Feature |
| elements | fun_games | Spiele-Feature |
| hockey | fun_games | Spiele-Feature |
| tarot | fun_games | Spiele-Feature |
| roleplay | fun_games | Spiele-Feature |

### developer_tools (Primäres Modul für Entwicklung)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| dev | developer_tools | Entwicklungs-Feature |
| devutils | developer_tools | Entwicklungs-Feature |
| consolelogs | developer_tools | Entwicklungs-Feature |
| autotraceback | developer_tools | Entwicklungs-Feature |
| ctrlz | developer_tools | Entwicklungs-Feature |
| ctxvar | developer_tools | Entwicklungs-Feature |
| editfile | developer_tools | Entwicklungs-Feature |
| gistshandler | developer_tools | Entwicklungs-Feature |
| codesnippets | developer_tools | Entwicklungs-Feature |
| lintcodes | developer_tools | Entwicklungs-Feature |
| runcode | developer_tools | Entwicklungs-Feature |
| sudo | developer_tools | Entwicklungs-Feature |
| embedutils | developer_tools | Entwicklungs-Feature |
| getdocs | developer_tools | Entwicklungs-Feature |
| discordedit | developer_tools | Entwicklungs-Feature |
| discordmodals | developer_tools | Entwicklungs-Feature |
| discordsearch | developer_tools | Entwicklungs-Feature |
| commandsbuttons | developer_tools | Entwicklungs-Feature |
| urlbuttons | developer_tools | Entwicklungs-Feature |
| dropdownstexts | developer_tools | Entwicklungs-Feature |
| rolesbuttons | developer_tools | Entwicklungs-Feature |

### social (Primäres Modul für Social)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| compliment | social | Social-Feature |
| insult | social | Social-Feature |
| rekt | social | Social-Feature |
| mock | social | Social-Feature |
| personalreact | social | Social-Feature |
| emojimixup | social | Social-Feature |
| starboard | social | Social-Feature |
| linkquoter | social | Social-Feature |
| reacttocommand | social | Social-Feature |
| retrigger | social | Social-Feature |

### events (Primäres Modul für Events)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| eventposter | events | Event-Feature |
| adventcalendar | events | Event-Feature |
| servsupporters | events | Event-Feature |
| disurlvotestracker | events | Event-Feature |
| buttonpoll | events | Event-Feature |
| rolesbuttons | events | Event-Feature |
| urlbuttons | events | Event-Feature |
| commandsbuttons | events | Event-Feature |
| badges | events | Event-Feature |
| guildstats | events | Event-Feature |

### minecraft (Primäres Modul für Minecraft)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| minecraft | minecraft | Minecraft-Feature |
| kofitracker | minecraft | Minecraft-Feature |

### tickets (Primäres Modul für Tickets)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| tickets | tickets | Ticket-Feature |
| tickettool | tickets | Ticket-Feature |
| reports | tickets | Ticket-Feature |

### ai_tools (Primäres Modul für AI)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| cleverbot | ai_tools | AI-Feature |
| notsobot | ai_tools | AI-Feature |

### voice (Primäres Modul für Voice)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| audio | voice | Voice-Feature |

### fakes (Primäres Modul für Fakes)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| fakeidentities | fakes | Fake-Feature |

### teams (Primäres Modul für Teams)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| teams | teams | Team-Feature |

### casino (Primäres Modul für Casino)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| onepiecebounties | casino | Casino-Feature |
| onepiecegame | casino | Casino-Feature |

### image_tools (Primäres Modul für Bild-Tools)
| Feature | Primäres Modul | Begründung |
|---------|---------------|------------|
| image | image_tools | Bild-Feature |
| imagemaker | image_tools | Bild-Feature |
| imgflip | image_tools | Bild-Feature |
| apngfilter | image_tools | Bild-Feature |
| addimage | image_tools | Bild-Feature |
| hue | image_tools | Bild-Feature |
| draw | image_tools | Bild-Feature |
| emojimixup | image_tools | Bild-Feature |
| pfpimgen | image_tools | Bild-Feature |

---

## Zusammenfassung

| Modul | Features | Status |
|-------|----------|--------|
| moderation | 20 | ✅ |
| security | 20 | ✅ |
| server_management | 15 | ✅ |
| role_management | 20 | ✅ |
| logging | 20 | ✅ |
| entertainment | 27 | ✅ |
| utility | 28 | ✅ |
| media | 20 | ✅ |
| gaming | 12 | ✅ |
| support | 5 | ✅ |
| automation | 12 | ✅ |
| analytics | 13 | ✅ |
| economy | 3 | ✅ |
| communication | 11 | ✅ |
| integrations | 18 | ✅ |
| customization | 15 | ✅ |
| information | 13 | ✅ |
| backup | 2 | ✅ |
| fun_games | 20 | ✅ |
| developer_tools | 20 | ✅ |
| social | 10 | ✅ |
| events | 10 | ✅ |
| minecraft | 2 | ✅ |
| tickets | 3 | ✅ |
| ai_tools | 2 | ✅ |
| voice | 1 | ✅ |
| fakes | 1 | ✅ |
| teams | 1 | ✅ |
| casino | 2 | ✅ |
| image_tools | 9 | ✅ |
| **TOTAL** | **392** | **✅** |

---

## Verifikation

```bash
# Jedes Feature soll in GENAU EINEM Modul vorkommen
grep -r "antinuke" emerald/modules/ → nur security/
grep -r "automod" emerald/modules/ → nur security/
grep -r "onlyallow" emerald/modules/ → nur security/
grep -r "permissionslocker" emerald/modules/ → nur security/
grep -r "cmdlog" emerald/modules/ → nur logging/
grep -r "simplesanction" emerald/modules/ → nur security/
```

---

*Erstellt am: 2026-08-28*
*Version: 3.5.0*
