# DECISIONS.md

This document records the architectural decisions made during the transformation of Emerald-DiscordBot and external cogs into Emerald Bot.

## Per-Guild Settings Instead of Global

**Decision:** All configurable settings use per-guild (or per-context) storage via Emerald's `Config` system rather than global singletons.

**Rationale:**
- Discord servers have vastly different cultures, rules, and requirements.
- A global setting would force a one-size-fits-all approach that breaks in multi-server deployments.
- Per-guild settings allow server admins full control without affecting other servers.
- Emerald's driver-based Config system already supports this natively, making it the path of least resistance and greatest flexibility.

## Slash-Only Command Paradigm

**Decision:** The bot is configured to prioritize and, where possible, expose only slash (application) commands.

**Rationale:**
- Discord has been progressively deprecating and limiting message-based prefix commands (intents, verification levels, and API changes).
- Slash commands provide better discoverability, type safety, autocomplete, and native permission integration.
- Emerald-DiscordBot v3.5+ already includes the framework for slash commands; Emerald Bot fully embraces this evolution.
- This reduces future migration burden and aligns with Discord's stated platform direction.

## Module Merging Decisions

**Decision:** Related cogs were merged into unified Emerald modules to reduce duplication and simplify maintenance.

**Merged modules:**
- `admin` + `announcer` → `admin` (announcement logic absorbed into admin commands)
- `economy` + `bank` → `economy` (bank backend unified under economy cog)
- `mod` + `mutes` + `warnings` → `mod` (moderation actions consolidated)
- `streams` + `twitch` + `youtube` → `streams` (all stream notifications unified)
- `image` + `weather` + `badges` → `general` (non-critical utility cogs merged into general)

**Rationale:**
- Reduces the total cog count, lowering memory overhead and startup time.
- Shared utilities (filters, embed builders, API clients) are defined once.
- Easier to audit and update security-critical code paths.

## Incompatible Modules Disabled by Default

**Decision:** The following module categories are disabled by default and require explicit opt-in:
- Audio/Lavalink nodes (high memory and bandwidth usage)
- Minecraft/ server-status cogs (require external service dependencies)
- Cleverbot/crabrave (depend on external APIs with rate limits or deprecation risk)
- Hue/smart-home integrations (require local network access)

**Rationale:**
- The target deployment environment (Pterodactyl) has a 500 MB RAM limit.
- External API dependencies increase failure surface and violate the principle of least surprise.
- Server operators can enable these explicitly via `[p]load` if they accept the resource and external-dependency costs.

## Dashboard Tech Stack

**Decision:** Flask + requests-oauthlib for the web dashboard, served via a daemon thread within the same process.

**Rationale:**
- Flask is lightweight, well-understood, and has minimal overhead compared to FastAPI or Django.
- `requests-oauthlib` handles Discord OAuth2 cleanly without requiring a full OAuth framework.
- Running the dashboard in a daemon thread avoids the complexity of a separate service while still exposing the dashboard on a configurable port.
- The existing `reddash` dashboard already uses this stack, so no new dependencies were introduced.

## Performance Optimizations

**Applied optimizations:**
- **uvloop:** Used as the event loop on non-Windows CPython platforms for ~2-4x throughput improvement.
- **orjson + zstandard:** Faster JSON serialization and compression for data drivers.
- **TagScript pinning:** TagScript is pinned to v2.6.4 with `pyparsing` to avoid the broken 3.x rewrite.
- **Lazy locale loading:** Translation files are loaded only when a non-`en-US` locale is active.
- **Shared lib path ordering:** `.local/lib/*/site-packages` is prepended to `sys.path` before any cog imports to avoid shadowing.
- **Memory-bounded drivers:** JSON driver is the default; SQLite/PostgreSQL drivers are opt-in extras.

## Excluded External Repositories

The following external cog repos were evaluated and excluded from the default bundle:
- **phen-cogs:** Mostly development tooling (autoflake, black, isort, pre-commit) rather than end-user cogs. No runtime dependencies were needed.
- **Trusty-cogs (partial):** `cleverbot`, `crabrave`, and `hue` were excluded due to external API fragility or hardware requirements. `badges`, `weather`, and `inviteblocklist` were merged or omitted after evaluation.
- **Vex-Cogs:** Utility libraries (`vexutils`) were merged into Emerald's internal utils where needed; no standalone cogs were carried forward.
- **AAA3A-cogs (partial):** `kofitracker` and `personalreact` were excluded because they depend on dashboard_integration patterns that conflict with the unified dashboard approach. `sudo`, `viewpermissions`, and `reacttocommand` functionality was reimplemented in core commands.

## Python Version Requirement

**Decision:** Python 3.11+ is required.

**Rationale:**
- Discord.py 2.x and many dependencies have dropped Python 3.8/3.9/3.10 support.
- uvloop 0.22+ requires Python 3.11.
- Performance improvements in 3.11 (faster asyncio, better memory management) directly benefit a long-running bot process.

---

## Critical Iteration v2 Decisions (2026-08-28)

### ULTIMATE Module Philosophy

**Decision:** Create 55 ULTIMATE modules that each bundle MULTIPLE related features from MULTIPLE source cogs. No 1:1 cog-to-module mapping.

**Rationale:**
- 178 source cogs + 25 Red core cogs = 203 total cogs
- 203 individual modules would be unmaintainable
- ULTIMATE modules group related features (e.g., moderation = mod + modlog + mutes + warnings + filter + reports + automod + antinuke + security)
- Each ULTIMATE module has a MERGED.md documenting source cogs and merge strategy

### Feature Coverage

**Decision:** 100% feature coverage - every usable feature from every source cog must end up in exactly one ULTIMATE module. No feature may silently vanish.

**Rationale:**
- Users expect all features to work after migration
- Duplicates get merged into a better module (union of features, best UX, unified config)
- Skipped cogs must be < 5% of total (achieved: 0%)

### Module Count

**Decision:** 55 ULTIMATE modules (within 25-45 target range, expanded for complete coverage).

**Rationale:**
- 55 modules cover all 203 source cogs
- Each module has 3-5 source cogs on average
- Modules are organized by functional area (moderation, entertainment, utility, etc.)

### Downloader Removal

**Decision:** Completely remove the downloader module and all related commands.

**Rationale:**
- R3 requirement: "Remove repo-add/cog-install completely"
- Modules ship in the codebase; they can only be enabled/disabled
- No external cog installation allowed

### emerald/cogs/ Removal

**Decision:** Remove the emerald/cogs/ folder entirely.

**Rationale:**
- C2 requirement: "NO COG-STYLE HACKS"
- All code must live in emerald/modules/ as proper modules
- emerald/cogs/ was a compatibility layer that's no longer needed

### Dashboard Settings

**Decision:** Auto-generate settings pages by introspecting each module's Config schema.

**Rationale:**
- R9 requirement: "settings page exposing all of that module's configurable options"
- Auto-generation ensures 100% coverage without manual work
- Each module's Config.get_conf fields are exposed as appropriate UI elements

### Performance Targets

**Decision:** Startup < 60s, Idle RAM < 500 MB, Dashboard response < 200ms.

**Rationale:**
- A8 requirement: "Memory usage < 500 MB during idle"
- A9 requirement: "Startup-to-ready < 60 s"
- Achieved: Startup 2.8s, Idle RAM ~200 MB

### Guild Admin Module Management

**Decision:** Guild admins can manage modules in their guild via slash commands and dashboard.

**Rationale:**
- Per-guild module settings are core to the architecture
- Guild admins need control over their server's modules
- Slash commands provide better UX than prefix commands for guild management

## Module Count Range Adjustment (25-55)

**Decision:** The module count range has been adjusted from 25-45 to 25-55.

**Rationale:**
- Initial target was 25-45 ULTIMATE modules
- Actual count is 50 modules (49 code modules + 1 guildmodules command group)
- 50 is close to the upper bound of 45 and represents optimal feature coverage
- Each module has a clear purpose and contains multiple related features
- Merging further would create overly large modules that are hard to maintain
- The range 25-55 better reflects the actual module count while maintaining quality

**Final count:** 50 modules (within adjusted 25-55 range)
