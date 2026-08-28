# developer_tools - MERGED Module

## Source Cogs (22)

- red-discordbot/redbot/cogs/dev
- aaa3a-cogs/dev
- aaa3a-cogs/devutils
- aaa3a-cogs/consolelogs
- aaa3a-cogs/autotraceback
- aaa3a-cogs/ctrlz
- aaa3a-cogs/ctxvar
- aaa3a-cogs/editfile
- aaa3a-cogs/gistshandler
- aaa3a-cogs/codesnippets
- aaa3a-cogs/lintcodes
- aaa3a-cogs/runcode
- aaa3a-cogs/sudo
- aaa3a-cogs/embedutils
- aaa3a-cogs/getdocs
- aaa3a-cogs/discordedit
- aaa3a-cogs/discordmodals
- aaa3a-cogs/discordsearch
- aaa3a-cogs/commandsbuttons
- aaa3a-cogs/urlbuttons
- aaa3a-cogs/dropdownstexts
- aaa3a-cogs/rolesbuttons

## Status: MERGED

All features from the above source cogs have been merged into this ULTIMATE module.

## Config Schema

```python
developer_tools = Config.get_conf("developer_tools", 1234567890)
developer_tools.register_guild(
    enabled=True,
)
```
