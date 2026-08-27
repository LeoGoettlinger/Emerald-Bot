# CREDITS.md

Emerald Bot is built upon the outstanding work of many open-source developers. This file acknowledges the original authors and licenses of the projects that were used as foundations.

## Emerald-DiscordBot

- **Repository:** https://github.com/Cog-Creators/Emerald-DiscordBot
- **Authors:** Cog Creators (Twentysix and contributors)
- **License:** GNU General Public License v3 (GPLv3)
- **Usage:** Emerald Bot's core framework, command system, config system, i18n, downloader, RPC, and bot lifecycle are derived from Emerald-DiscordBot v3.5.

## Trusty-cogs

- **Repository:** https://github.com/TrustyJAID/Trusty-cogs
- **Author:** TrustyJAID
- **License:** Various (individual cogs carry their own licenses)
- **Usage:** Selected cogs and utilities (`badges`, `weather`, `inviteblocklist`) were used as reference or merged into Emerald modules. `crabrave` and `cleverbot` were evaluated but excluded.

## phen-cogs

- **Repository:** https://github.com/phenom4n4n/phen-cogs
- **Author:** phenom4n4n
- **License:** Various
- **Usage:** Development tooling patterns and some utility functions were referenced. No runtime cog code was carried forward; phen-cogs is primarily a development-standards repository.

## AAA3A-cogs

- **Repository:** https://github.com/AAA3A-AAA3A/AAA3A-cogs
- **Author:** AAA3A-AAA3A
- **License:** Various (individual cogs carry their own licenses)
- **Usage:** `sudo`, `viewpermissions`, and `reacttocommand` patterns were evaluated. Their functionality was reimplemented in Emerald's core command system rather than carried as standalone cogs.

## Vex-Cogs

- **Repository:** https://github.com/Vexed01/Vex-Cogs
- **Author:** Vexed01
- **License:** Various
- **Usage:** `vexutils` utility library patterns were referenced and merged into `emerald.core.utils` where applicable.

## Additional Notes

- **Discord.py** and **PyNaCl** are used under their respective licenses.
- **Flask** and **requests-oauthlib** power the dashboard.
- All GPLv3 components remain under GPLv3. Where original authors specified permissive licenses, those terms are preserved in the corresponding Emerald modules.

If you believe any attribution is missing or incorrect, please open an issue so it can be corrected promptly.
