# events - MERGED Module

## Source Cogs (10)

- aaa3a-cogs/eventposter
- aaa3a-cogs/adventcalendar
- aaa3a-cogs/servsupporters
- aaa3a-cogs/disurlvotestracker
- aaa3a-cogs/buttonpoll
- aaa3a-cogs/rolesbuttons
- aaa3a-cogs/urlbuttons
- aaa3a-cogs/commandsbuttons
- trusty-cogs/badges
- aaa3a-cogs/guildstats

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
events = Config.get_conf("events", 1234567890)
events.register_guild(
    enabled=True,
)
```
