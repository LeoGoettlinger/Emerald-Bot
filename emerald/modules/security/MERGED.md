# security - MERGED Module

## Source Cogs (12)

- aaa3a-cogs/antinuke
- aaa3a-cogs/security
- trusty-cogs/automod
- aaa3a-cogs/simplesanction
- aaa3a-cogs/onlyallow
- aaa3a-cogs/permissionslocker
- aaa3a-cogs/cmdlog
- aaa3a-cogs/caseinsensitive
- phen-cogs/antihonde
- aaa3a-cogs/honeypot
- aaa3a-cogs/altdentifier
- aaa3a-cogs/ip

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
security = Config.get_conf("security", 1234567890)
security.register_guild(
    enabled=True,
)
```

## Final Feature List (after deduplication)

### Primary Features (security owns these)
- antinuke (moved from moderation)
- automod (moved from moderation)
- onlyallow (moved from moderation AND automation)
- permissionslocker (moved from server_management AND role_management)
- simplesanction (moved from moderation)
- honeypot
- altdentifier
- ip
- antiraid
- antibot

### Removed Duplicates
- antinuke was in moderation → moved to security
- automod was in moderation → moved to security
- onlyallow was in moderation + automation → moved to security
- permissionslocker was in server_management + role_management → moved to security
- simplesanction was in moderation → moved to security
