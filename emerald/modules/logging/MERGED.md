# logging - MERGED Module

## Source Cogs (8)

- red-discordbot/redbot/cogs/modlog
- aaa3a-cogs/consolelogs
- aaa3a-cogs/autotraceback
- aaa3a-cogs/ctrlz
- aaa3a-cogs/exportchannel
- aaa3a-cogs/cmdlog
- aaa3a-cogs/caseinsensitive
- trusty-cogs/extendedmodlog

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
logging = Config.get_conf("logging", 1234567890)
logging.register_guild(
    enabled=True,
)
```

## Final Feature List (after deduplication)

### Primary Features (logging owns these)
- modlog
- consolelogs
- autotraceback
- ctrlz
- exportchannel
- extendedmodlog
- cmdlog (moved from moderation)
- caseinsensitive

### Removed Duplicates
- cmdlog was in moderation → moved to logging
