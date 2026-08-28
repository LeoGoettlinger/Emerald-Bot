# analytics - MERGED Module

## Source Cogs (14)

- red-discordbot/redbot/cogs/serverstats
- red-discordbot/redbot/cogs/uptime
- trusty-cogs/serverstats
- aaa3a-cogs/guildstats
- aaa3a-cogs/presencechart
- aaa3a-cogs/disurlvotestracker
- aaa3a-cogs/rumblerotifier
- aaa3a-cogs/servsupporters
- phen-cogs/banchart
- phen-cogs/stattrack
- phen-cogs/betteruptime
- vex-cogs/covidgraph
- vex-cogs/googletrends
- trusty-cogs/inviteblocklist

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
analytics = Config.get_conf("analytics", 1234567890)
analytics.register_guild(
    enabled=True,
)
```
