# moderation - MERGED Module

## Source Cogs (15)

- red-discordbot/redbot/cogs/mod
- red-discordbot/redbot/cogs/modlog
- red-discordbot/redbot/cogs/mutes
- red-discordbot/redbot/cogs/warnings
- red-discordbot/redbot/cogs/filter
- red-discordbot/redbot/cogs/reports
- trusty-cogs/automod
- aaa3a-cogs/antinuke
- aaa3a-cogs/security
- aaa3a-cogs/simplesanction
- aaa3a-cogs/onlyallow
- vex-cogs/cmdlog
- vex-cogs/caseinsensitive
- phen-cogs/banchart
- phen-cogs/antihonde

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
moderation = Config.get_conf("moderation", 1234567890)
moderation.register_guild(
    enabled=True,
)
```

## Final Feature List (after deduplication)

### Primary Features (moderation owns these)
- ban
- kick
- mute
- warn
- filter
- slowmode
- tempban
- tempmute
- voiceban
- voicekick

### Removed Duplicates (moved to security)
- antinuke → security
- automod → security
- onlyallow → security
- simplesanction → security

### Removed Duplicates (moved to logging)
- cmdlog → logging
