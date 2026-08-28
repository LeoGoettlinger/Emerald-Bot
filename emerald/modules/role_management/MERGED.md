# role_management - MERGED Module

## Source Cogs (7)

- aaa3a-cogs/rolesbuttons
- aaa3a-cogs/temproles
- aaa3a-cogs/memberprefix
- trusty-cogs/roletools
- phen-cogs/roleutils
- phen-cogs/permissionslocker
- aaa3a-cogs/viewpermissions

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
role_management = Config.get_conf("role_management", 1234567890)
role_management.register_guild(
    enabled=True,
)
```
