# integrations - MERGED Module

## Source Cogs (19)

- trusty-cogs/reddit
- trusty-cogs/tweets
- trusty-cogs/spotify
- trusty-cogs/nasa
- trusty-cogs/twitch
- aaa3a-cogs/webhook
- aaa3a-cogs/embedutils
- aaa3a-cogs/discordedit
- aaa3a-cogs/discordmodals
- aaa3a-cogs/discordsearch
- aaa3a-cogs/gistshandler
- aaa3a-cogs/getdocs
- aaa3a-cogs/codesnippets
- phen-cogs/pfpimgen
- phen-cogs/webhook
- vex-cogs/github
- vex-cogs/ghissues
- vex-cogs/fivemstatus
- aaa3a-cogs/minecraft

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
integrations = Config.get_conf("integrations", 1234567890)
integrations.register_guild(
    enabled=True,
)
```
