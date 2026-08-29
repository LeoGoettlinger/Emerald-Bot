# FEATURE_OWNERSHIP.md

**Prinzip:** Jedes Feature existiert in GENAU EINEM Modul.

**Modul-Anzahl:** 46 (Range: 25-55)
**Source Cogs:** 178
**Code Features:** 161
**Dokumentierte Features:** 161

---

## Feature-Zuweisung

### admin
| Feature | Begründung |
|---------|------------|
| addrole | Admin-Befehl zum Hinzufügen von Rollen zu Mitgliedern |
| removerole | Admin-Befehl zum Entfernen von Rollen von Mitgliedern |
| editrole | Admin-Befehl zum Bearbeiten von Rollen (Farbe, Name) |
| announce | Admin-Befehl zum Senden von Ankündigungen |
| announceset | Admin-Befehl zum Konfigurieren der Ankündigungseinstellungen |

### alias
| Feature | Begründung |
|---------|------------|
| alias | Alias-Befehl zum Anzeigen und Verwalten von Aliasen |
| global_ | Globale Alias-Verwaltung |
| add_alias | Alias hinzufügen |
| edit_alias | Alias bearbeiten |
| delete_alias | Alias löschen |

### aliases
| Feature | Begründung |
|---------|------------|
| aliases | Befehl zum Anzeigen aller Aliase eines Befehls |
| aliasesinfo | Info-Befehl für das Aliases-Modul |

### analytics
| Feature | Begründung |
|---------|------------|
| serverstats | Server-Statistiken anzeigen |
| uptime | Bot-Uptime anzeigen |
| guildstats | Gilden-Statistiken |
| presencechart | Präsenz-Diagramm |
| servsupporters | Server-Unterstützer anzeigen |
| banchart | Bann-Diagramm |
| stattrack | Statistik-Verfolgung |
| betteruptime | Erweiterte Uptime-Anzeige |
| inviteblocklist | Einladungs-Blockliste |
| covidgraph | COVID-Diagramm |
| googletrends | Google Trends |

### automation
| Feature | Begründung |
|---------|------------|
| *Dashboard-UI-Kategorie* | Features sind in reacttocommand, commandsbuttons, urlbuttons, dropdownstexts, retrigger dokumentiert |

### backup
| Feature | Begründung |
|---------|------------|
| exportchannel | Kanal-Nachrichten exportieren |

### calculator
| Feature | Begründung |
|---------|------------|
| calculate | Mathematische Berechnungen durchführen |

### cleanup
| Feature | Begründung |
|---------|------------|
| cleanup | Nachrichten bereinigen (Basis-Befehl) |
| text | Nach Text filtern und löschen |
| user | Nach Benutzer filtern und löschen |
| after | Nachrichten nach einem bestimmten Zeitpunkt löschen |
| before | Nachrichten vor einem bestimmten Zeitpunkt löschen |
| between | Nachrichten zwischen zwei Zeitpunkten löschen |
| messages | Eine bestimmte Anzahl von Nachrichten löschen |
| cleanup_bot | Bot-Nachrichten löschen |
| cleanup_self | Eigene Nachrichten löschen |
| cleanup_duplicates | Duplikate löschen |
| cleanupset | Bereinigungseinstellungen konfigurieren |

### communication
| Feature | Begründung |
|---------|------------|
| *Dashboard-UI-Kategorie* | Features sind in translate, weather, timechannel, customping, disboardreminder dokumentiert |

### customcom
| Feature | Begründung |
|---------|------------|
| customcom | Benutzerdefinierte Befehle verwalten |
| cc_raw | Rohdaten eines Custom Commands anzeigen |
| cc_search | Custom Commands durchsuchen |
| cc_create | Custom Command erstellen |
| cc_create_random | Zufälligen Custom Command erstellen |
| cc_create_simple | Einfachen Custom Command erstellen |
| cc_cooldown | Cooldown für Custom Command setzen |
| cc_delete | Custom Command löschen |
| cc_edit | Custom Command bearbeiten |
| cc_list | Custom Commands auflisten |

### customization
| Feature | Begründung |
|---------|------------|
| draw | Zeichnungstool |
| emojimixup | Emoji-Mixing |
| hue | Farbton-Anpassung |
| editfile | Datei bearbeiten |
| ctxvar | Kontext-Variablen |

### developer_tools
| Feature | Begründung |
|---------|------------|
| dev | Entwickler-Befehle |
| devutils | Entwerkzeuge |
| codesnippets | Code-Snippets |
| lintcodes | Code-Linting |
| runcode | Code ausführen |
| sudo | Sudo-Befehle |

### economy
| Feature | Begründung |
|---------|------------|
| economy | Wirtschaftssystem (Währung, Arbeit, Shop) |
| alignment | Ausrichtung/Alignment |

### entertainment
| Feature | Begründung |
|---------|------------|
| botsaysgame | Bot-sagt-Spiel |
| fastclickgame | Schnellklick-Spiel |
| guessthecandygame | Rate-das-Süßigkeit-Spiel |
| memorygame | Memory-Spiel |
| blackteagame | Schwarzee-Spiel |
| acronymgame | Akronym-Spiel |
| wordlegame | Wortle-Spiel |
| mafiagame | Mafia-Spiel |
| russianroulettegame | Russisch-Roulette-Spiel |
| splitorstealgame | Teile-und-Beute-Spiel |
| rolloutgame | Rollout-Spiel |
| connect4 | Vier gewinnt |
| plaguegame | Pest-Spiel |
| typeracer | Typen-Rennen |
| ratings | Bewertungen |
| petpet | Pet-Pet |
| bingo | Bingo |
| cah | Cards Against Humanity |
| crabrave | Crab Rave |
| elements | Periodensystem |
| tarot | Tarot-Karten |
| roleplay | Rollenspiel |
| onepiecebounties | One Piece Kopfjagd |
| onepiecegame | One Piece Spiel |

### events
| Feature | Begründung |
|---------|------------|
| eventposter | Event-Poster |
| adventcalendar | Adventskalender |
| buttonpoll | Button-Umfrage |
| badges | Abzeichen |

### filter
| Feature | Begründung |
|---------|------------|
| filter | Wortfilter verwalten |
| filterset | Filter-Einstellungen |
| filter_default_name | Standard-Filtername |
| filter_ban | Filter-Ban |
| filter_add | Filter-Wort hinzufügen |
| filter_remove | Filter-Wort entfernen |
| filter_names | Namensfilter |
| filter_channel | Kanal-Filter |

### fun
| Feature | Begründung |
|---------|------------|
| vowelreplace | Vokalersetzung |
| textflip | Text umdrehen |
| regional | Regional-Indikatoren |
| space | Leerzeichen-Hinzufügung |
| oof | Oof-Effekt |
| react | Reaktion hinzufügen |

### gaming
| Feature | Begründung |
|---------|------------|
| minecraft | Minecraft-Server-Status |
| karutadropleaderboard | Karuta-Drop-Bestenliste |
| disurlvotestracker | DISURL-Abstimmungs-Tracker |
| rumbleroyaleutils | Rumble Royale Utils |
| rumblerotifier | Rumble-Benachrichtigung |
| runescape | RuneScape |
| destiny | Destiny |
| hockey | Hockey |
| fivemstatus | FiveM-Server-Status |
| kofitracker | KOFI-Tracker |

### general
| Feature | Begründung |
|---------|------------|
| choose | Auswahl treffen |
| roll | Würfeln |
| flip | Münzwurf |
| rps | Schere, Stein, Papier |
| 8ball | 8-Ball |
| stopwatch | Stoppuhr |
| lmgtfy | Lass-mich-das-für-dich-googeln |
| hug | Umarmung |
| serverinfo | Server-Informationen |

### image
| Feature | Begründung |
|---------|------------|
| imgur_search | Imgur-Suche |
| imgur_subreddit | Imgur-Subreddit |
| imgurcreds | Imgur-Anmeldedaten |
| gif | GIF-Suche |
| gifr | GIF-Suche (Reddit) |
| giphycreds | Giphy-Anmeldedaten |

### information
| Feature | Begründung |
|---------|------------|
| dictionary | Wörterbuch |
| discordsearch | Discord-Suche |
| seen | Zuletzt gesehen |
| snipe | Nachricht schnippen |
| citation | Zitat |
| status | Status-Informationen |

### integrations
| Feature | Begründung |
|---------|------------|
| tweets | Twitter-Integration |
| spotify | Spotify-Integration |
| nasa | NASA-Integration |
| twitch | Twitch-Integration |
| webhook | Webhooks |
| embedutils | Embed-Dienstprogramme |
| discordedit | Discord-Bearbeitung |
| discordmodals | Discord-Modale |
| gistshandler | GitHub Gist-Handler |
| getdocs | Dokumentation abrufen |
| github | GitHub-Integration |
| ghissues | GitHub-Issues |
| pfpimgen | Profilbild-Generator |

### logging
| Feature | Begründung |
|---------|------------|
| modlog | Moderationsprotokoll |
| consolelogs | Konsolenprotokolle |
| autotraceback | Automatische Tracebacks |
| ctrlz | Rückgängig |
| extendedmodlog | Erweitertes Moderationsprotokoll |
| cmdlog | Befehlsprotokoll |
| caseinsensitive | Groß-/Kleinschreibung ignorieren |

### media
| Feature | Begründung |
|---------|------------|
| streams | Stream-Benachrichtigungen |
| audio | Audio-Wiedergabe |
| imagemaker | Bild-Ersteller |
| imgflip | Imgflip-Memes |
| apngfilter | APNG-Filter |
| addimage | Bild hinzufügen |
| reddit | Reddit-Integration |
| autoping | Auto-Ping |
| starboard | Starboard |
| linkquoter | Link-Zitat |

### misc
| Feature | Begründung |
|---------|------------|
| beautify | Code verschönern |
| minify | Code minimieren |
| forcemention | Erzwinge Erwähnung |
| rumblenotifier | Rumble-Benachrichtigung |

### mod
| Feature | Begründung |
|---------|------------|
| ban | Benutzer bannen |
| kick | Benutzer kicken |
| slowmode | Slowmode setzen |
| tempban | Temporärer Bann |
| voiceban | Sprachbann |
| voicekick | Sprach-Kick |
| massban | Massen-Bann |
| softban | Soft-Bann |
| unban | Bann aufheben |
| modset | Moderationseinstellungen |
| mentionspam | Mention-Spam-Schutz |
| deleterepeats | Wiederholungen löschen |
| reinvite | Re-Einladung |
| requirereason | Grund erforderlich |
| defaultdays | Standard-Tage |
| defaultduration | Standard-Dauer |
| tracknicknames | Nicknames verfolgen |
| trackallnames | Alle Namen verfolgen |

### moderation
| Feature | Begründung |
|---------|------------|
| *Dashboard-UI-Kategorie* | Features sind in mod, mutes, warnings, filter, modlog dokumentiert |

### modlog
| Feature | Begründung |
|---------|------------|
| case | Fall anzeigen |
| casesfor | Fälle für ein Mitglied |
| listcases | Fälle auflisten |
| reason | Grund für einen Fall |

### mutes
| Feature | Begründung |
|---------|------------|
| mute | Benutzer stumm schalten |
| tempmute | Temporär stumm schalten |
| voicemute | Sprachstummschaltung |
| voiceunmute | Sprach-Stummschaltung aufheben |
| unmute | Stummschaltung aufheben |
| mutechannel | Kanal stumm schalten |
| unmutechannel | Kanal-Stummschaltung aufheben |
| muteset | Stummschaltungseinstellungen |

### permissions
| Feature | Begründung |
|---------|------------|
| permissions | Berechtigungen verwalten |
| permissions_acl | Access Control List |
| permissions_addglobalrule | Globale Regel hinzufügen |
| permissions_addguildrule | Gilden-Regel hinzufügen |
| permissions_removeglobalrule | Globale Regel entfernen |
| permissions_removeguildrule | Gilden-Regel entfernen |
| permissions_setdefaultguildrule | Standard-Gilden-Regel setzen |
| permissions_setdefaultglobalrule | Standard-Globale-Regel setzen |
| permissions_clearglobalrules | Globale Regeln löschen |

### reacttocommand
| Feature | Begründung |
|---------|------------|
| reacttocommand | Reaktionen in Befehle umwandeln |
| add | Reaktion-Befehl hinzufügen |
| remove | Reaktion-Befehl entfernen |
| clear | Reaktion-Befehle löschen |
| purge | Reaktion-Befehle bereinigen |

### reminders
| Feature | Begründung |
|---------|------------|
| remindme | Erinnerung erstellen |
| remind | Erinnerung für andere |
| reminder | Erinnerung verwalten |
| fifo | FIFO-Warteschlange |
| say | Bot spricht |
| timetips | Zeit-Tipps |
| timezone | Zeitzone |
| list | Erinnerungen auflisten |
| remove | Erinnerung entfernen |
| edit | Erinnerung bearbeiten |
| text | Erinnerungstext |
| expires | Ablaufdatum |

### reports
| Feature | Begründung |
|---------|------------|
| report | Meldung senden |
| reportset | Meldungseinstellungen |
| reportset_output | Ausgabe konfigurieren |
| reportset_toggle | Meldung ein/aus |
| report_cleanup | Meldungen bereinigen |
| response | Antwort auf Meldung |

### role_management
| Feature | Begründung |
|---------|------------|
| rolesbuttons | Rollen-Buttons |
| temproles | Temporäre Rollen |
| memberprefix | Mitgliedspräfix |
| roletools | Rollen-Werkzeuge |
| roleutils | Rollen-Dienstprogramme |
| viewpermissions | Berechtigungen anzeigen |

### security
| Feature | Begründung |
|---------|------------|
| antinuke | Anti-Nuke-Schutz |
| automod | Automatische Moderation |
| simplesanction | Einfache Sanktionen |
| onlyallow | Nur erlauben |
| permissionslocker | Berechtigungs-Sperre |
| honeypot | Honigtopf |
| altdentifier | Alternativer Identifikator |
| ip | IP-Tracking |
| antihonde | Anti-Hunde-Schutz |

### server_management
| Feature | Begründung |
|---------|------------|
| *Dashboard-UI-Kategorie* | Features sind in admin, alias, customcom, permissions, cleanup, clearchannel dokumentiert |

### serverstats
| Feature | Begründung |
|---------|------------|
| avatar | Avatar anzeigen |
| emoji | Emoji-Informationen |
| botstats | Bot-Statistiken |
| channeledit | Kanal bearbeiten |
| channel_name | Kanalname ändern |
| channel_position | Kanalposition ändern |
| channel_sync | Kanal synchronisieren |
| channel_nsfw | NSFW-Status ändern |
| channel_topic | Kanalthema ändern |
| channel_bitrate | Bitrate ändern |
| channel_userlimit | Benutzerlimit ändern |
| edit_channel_perms | Kanalberechtigungen bearbeiten |

### social
| Feature | Begründung |
|---------|------------|
| compliment | Kompliment |
| insult | Beleidigung |
| rekt | Rekt |
| mock | Nachahmen |
| personalreact | Persönliche Reaktion |

### streams
| Feature | Begründung |
|---------|------------|
| twitchstream | Twitch-Stream |
| youtubestream | YouTube-Stream |
| picarto | Picarto-Stream |
| kickstream | Kick-Stream |

### support
| Feature | Begründung |
|---------|------------|
| tickets | Ticket-System |
| tickettool | Ticket-Werkzeug |
| reports | Meldungen |
| cmdchannel | Befehlskanal |
| clearchannel | Kanal löschen |

### tags
| Feature | Begründung |
|---------|------------|
| invoketag | Tag aufrufen |
| tags | Tags verwalten |
| tag | Tag anzeigen |
| tag_add | Tag hinzufügen |
| tag_pastebin | Tag aus Pastebin |
| tag_alias | Tag-Alias |
| tag_unalias | Tag-Alias entfernen |
| tag_edit | Tag bearbeiten |
| tag_append | Tag ergänzen |

### translate
| Feature | Begründung |
|---------|------------|
| translate | Text übersetzen |
| translateset | Übersetzungseinstellungen |
| translate_settings | Einstellungen anzeigen |
| translate_stats | Übersetzungsstatistiken |
| blacklist | Schwarze Liste |
| whitelist | Weiße Liste |
| react | Reaktions-Übersetzung |
| multiple | Mehrfache Übersetzung |
| timeout | Zeitüberschreitung |
| flag | Flaggen-Übersetzung |

### trivia
| Feature | Begründung |
|---------|------------|
| trivia | Trivia-Spiel |
| triviaset | Trivia-Einstellungen |
| triviaset_max_score | Maximaler Punktestand |
| triviaset_timelimit | Zeitlimit |
| triviaset_stopafter | Stoppen nach |
| triviaset_allowoverride | Überschreiben erlauben |
| triviaset_use_spoilers | Spoiler verwenden |
| triviaset_bot_plays | Bot spielt mit |
| triviaset_reveal_answer | Antwort enthüllen |
| triviaset_payout_multiplier | Auszahlungsmultiplikator |
| triviaset_custom | Benutzerdefinierte Trivia |
| custom_trivia_list | Benutzerdefinierte Trivia-Liste |

### uptime
| Feature | Begründung |
|---------|------------|
| uptimeresponderinfo | Uptime-Responder-Info |
| uptimeresponderport | Uptime-Responder-Port |

### utility
| Feature | Begründung |
|---------|------------|
| *Dashboard-UI-Kategorie* | Features sind in general, misc, reminders, translate, conversions, encoding dokumentiert |

### warnings
| Feature | Begründung |
|---------|------------|
| warn | Verwarnung erteilen |
| warningset | Verwarnungseinstellungen |
| allowcustomreasons | Eigene Gründe erlauben |
| senddm | DM senden |
| showmoderator | Moderator anzeigen |
| warnchannel | Verwarnungskanal |
| usewarnchannel | Verwarnungskanal verwenden |
| sendtodms | An DMs senden |
| warnaction | Verwarnungsaktion |
| action_add | Aktion hinzufügen |
| action_del | Aktion löschen |
| warnreason | Verwarnungsgrund |
| reason_create | Grund erstellen |
| reason_del | Grund löschen |
| reasonlist | Grundliste |

---

## Dashboard-UI-Kategorien

Die folgenden Module sind ausschließlich Kategorien für die Dashboard-Oberfläche.
Alle Features sind in den entsprechenden Fein-Modulen dokumentiert:

| Kategorie | Enthaltene Fein-Module |
|-----------|------------------------|
| moderation | mod, mutes, warnings, filter, modlog |
| entertainment | fun, trivia, calculator, gaming |
| utility | general, misc, reminders, translate |

---

*Erstellt am: 2026-08-29*
*Version: 3.5.0*
