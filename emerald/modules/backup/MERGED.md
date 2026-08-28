# backup - MERGED Module

## Source Cogs (2)

- aaa3a-cogs/exportchannel
- aaa3a-cogs/ctrlz

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
backup = Config.get_conf("backup", 1234567890)
backup.register_guild(
    enabled=True,
)
```
