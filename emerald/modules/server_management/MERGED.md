# server_management - MERGED Module

## Source Cogs (16)

- red-discordbot/redbot/cogs/admin
- red-discordbot/redbot/cogs/alias
- red-discordbot/redbot/cogs/customcom
- red-discordbot/redbot/cogs/permissions
- red-discordbot/redbot/cogs/cleanup
- trusty-cogs/roletools
- aaa3a-cogs/rolesbuttons
- aaa3a-cogs/cmdchannel
- aaa3a-cogs/clearchannel
- aaa3a-cogs/transferchannel
- aaa3a-cogs/viewpermissions
- aaa3a-cogs/memberprefix
- phen-cogs/prefix
- phen-cogs/roleutils
- phen-cogs/permissionslocker
- trusty-cogs/inviteblocklist

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
server_management = Config.get_conf("server_management", 1234567890)
server_management.register_guild(
    enabled=True,
)
```
