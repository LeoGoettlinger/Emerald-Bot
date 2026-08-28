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

### moderation
| Feature | Begründung |
|---------|------------|
| ban | Kern-Moderation |
| kick | Kern-Moderation |
| mute | Kern-Moderation |
| warn | Kern-Moderation |
| slowmode | Kern-Moderation |
| tempban | Kern-Moderation |
| tempmute | Kern-Moderation |
| voiceban | Kern-Moderation |
| voicekick | Kern-Moderation |

### security
| Feature | Begründung |
|---------|------------|
| antinuke | Sicherheits-Feature |
| automod | Sicherheits-Feature |
| simplesanction | Sicherheits-Feature |
| onlyallow | Sicherheits-Feature |
| permissionslocker | Sicherheits-Feature |
| honeypot | Sicherheits-Feature |
| altdentifier | Sicherheits-Feature |
| ip | Sicherheits-Feature |
| antiraid | Sicherheits-Feature |
| antibot | Sicherheits-Feature |

### server_management
| Feature | Begründung |
|---------|------------|
| admin | Server-Konfiguration |
| alias | Server-Konfiguration |
| aliases | Server-Konfiguration |
| customcom | Server-Konfiguration |
| permissions | Server-Konfiguration |
| cleanup | Server-Konfiguration |
| prefix | Server-Konfiguration |
| serverdescription | Server-Konfiguration |
| greeting | Server-Konfiguration |
| goodbye | Server-Konfiguration |

### role_management
| Feature | Begründung |
|---------|------------|
| rolesbuttons | Rollen-Feature |
| temproles | Rollen-Feature |
| memberprefix | Rollen-Feature |
| roletools | Rollen-Feature |
| roleutils | Rollen-Feature |
| viewpermissions | Rollen-Feature |
| addrole | Rollen-Feature |
| removerole | Rollen-Feature |
| createrole | Rollen-Feature |
| deleterole | Rollen-Feature |

### logging
| Feature | Begründung |
|---------|------------|
| modlog | Logging-Feature |
| consolelogs | Logging-Feature |
| autotraceback | Logging-Feature |
| ctrlz | Logging-Feature |
| extendedmodlog | Logging-Feature |
| cmdlog | Logging-Feature |
| caseinsensitive | Logging-Feature |
| edits | Logging-Feature |
| deletes | Logging-Feature |
| joins | Logging-Feature |

### entertainment
| Feature | Begründung |
|---------|------------|
| fun | Unterhaltung-Feature |
| trivia | Unterhaltung-Feature |
| calculator | Unterhaltung-Feature |
| botsaysgame | Unterhaltung-Feature |
| fastclickgame | Unterhaltung-Feature |
| guessthecandygame | Unterhaltung-Feature |
| memorygame | Unterhaltung-Feature |
| blackteagame | Unterhaltung-Feature |
| acronymgame | Unterhaltung-Feature |
| wordlegame | Unterhaltung-Feature |

### utility
| Feature | Begründung |
|---------|------------|
| general | Utility-Feature |
| misc | Utility-Feature |
| reminders | Utility-Feature |
| conversions | Utility-Feature |
| encoding | Utility-Feature |
| timestamp | Utility-Feature |

### media
| Feature | Begründung |
|---------|------------|
| image | Media-Feature |
| streams | Media-Feature |
| starboard | Media-Feature |
| linkquoter | Media-Feature |
| audio | Media-Feature |
| imagemaker | Media-Feature |
| imgflip | Media-Feature |
| apngfilter | Media-Feature |
| addimage | Media-Feature |
| reddit | Media-Feature |

### gaming
| Feature | Begründung |
|---------|------------|
| minecraft | Gaming-Feature |
| karutadropleaderboard | Gaming-Feature |
| disurlvotestracker | Gaming-Feature |
| rumbleroyaleutils | Gaming-Feature |
| rumblerotifier | Gaming-Feature |
| runescape | Gaming-Feature |
| destiny | Gaming-Feature |
| hockey | Gaming-Feature |
| fivemstatus | Gaming-Feature |

### support
| Feature | Begründung |
|---------|------------|
| tickets | Support-Feature |
| tickettool | Support-Feature |
| reports | Support-Feature |
| cmdchannel | Support-Feature |
| clearchannel | Support-Feature |

### automation
| Feature | Begründung |
|---------|------------|
| reacttocommand | Automation-Feature |
| commandsbuttons | Automation-Feature |
| urlbuttons | Automation-Feature |
| dropdownstexts | Automation-Feature |
| lastmentions | Automation-Feature |
| retrigger | Automation-Feature |

### analytics
| Feature | Begründung |
|---------|------------|
| serverstats | Analytics-Feature |
| uptime | Analytics-Feature |
| guildstats | Analytics-Feature |
| presencechart | Analytics-Feature |
| servsupporters | Analytics-Feature |
| banchart | Analytics-Feature |
| stattrack | Analytics-Feature |
| betteruptime | Analytics-Feature |
| inviteblocklist | Analytics-Feature |

### economy
| Feature | Begründung |
|---------|------------|
| economy | Wirtschaft-Feature |
| alignment | Wirtschaft-Feature |

### communication
| Feature | Begründung |
|---------|------------|
| translate | Kommunikation-Feature |
| weather | Kommunikation-Feature |
| timechannel | Kommunikation-Feature |
| customping | Kommunikation-Feature |
| disboardreminder | Kommunikation-Feature |
| mentionprefix | Kommunikation-Feature |
| getloc | Kommunikation-Feature |
| reach | Kommunikation-Feature |
| madtranslate | Kommunikation-Feature |

### integrations
| Feature | Begründung |
|---------|------------|
| tweets | Integrations-Feature |
| spotify | Integrations-Feature |
| nasa | Integrations-Feature |
| twitch | Integrations-Feature |
| webhook | Integrations-Feature |
| embedutils | Integrations-Feature |
| discordedit | Integrations-Feature |
| discordmodals | Integrations-Feature |
| gistshandler | Integrations-Feature |
| getdocs | Integrations-Feature |

### customization
| Feature | Begründung |
|---------|------------|
| draw | Anpassung-Feature |
| emojimixup | Anpassung-Feature |
| hue | Anpassung-Feature |

### information
| Feature | Begründung |
|---------|------------|
| dictionary | Information-Feature |
| discordsearch | Information-Feature |
| seen | Information-Feature |
| snipe | Information-Feature |
| citation | Information-Feature |
| status | Information-Feature |

### backup
| Feature | Begründung |
|---------|------------|
| exportchannel | Backup-Feature |

### developer_tools
| Feature | Begründung |
|---------|------------|
| dev | Entwicklungs-Feature |
| devutils | Entwicklungs-Feature |
| codesnippets | Entwicklungs-Feature |
| lintcodes | Entwicklungs-Feature |
| runcode | Entwicklungs-Feature |
| sudo | Entwicklungs-Feature |

### social
| Feature | Begründung |
|---------|------------|
| compliment | Social-Feature |
| insult | Social-Feature |
| rekt | Social-Feature |
| mock | Social-Feature |
| personalreact | Social-Feature |

### events
| Feature | Begründung |
|---------|------------|
| eventposter | Event-Feature |
| adventcalendar | Event-Feature |
| buttonpoll | Event-Feature |
| badges | Event-Feature |

---

## Verifikation

```bash
# Jedes Feature soll in GENAU EINEM Modul vorkommen
grep -r "antinuke" emerald/modules/ --include="*.py" -l → nur security/
grep -r "automod" emerald/modules/ --include="*.py" -l → nur security/
grep -r "onlyallow" emerald/modules/ --include="*.py" -l → nur security/
grep -r "permissionslocker" emerald/modules/ --include="*.py" -l → nur security/
grep -r "cmdlog" emerald/modules/ --include="*.py" -l → nur logging/
grep -r "simplesanction" emerald/modules/ --include="*.py" -l → nur security/
```

---

*Erstellt am: 2026-08-28*
*Version: 3.5.0*
