# PTERODACTYL.md

Deployment guide for running Emerald Bot on Pterodactyl Panel.

## Server Requirements

| Resource | Requirement |
|----------|-------------|
| **OS** | Ubuntu 22.04+ / Debian 12+ |
| **Python** | 3.11+ (3.12 recommended) |
| **RAM** | 500 MB minimum, 1 GB recommended |
| **Storage** | 2 GB minimum (for data, logs, and lib) |
| **Node.js** | Not required |
| **Network** | Outbound HTTPS (Discord API, OAuth endpoints) |

## Environment Variables

Create a `.env` file in the instance root (`/home/container/.env`):

| Variable | Required | Description |
|----------|----------|-------------|
| `TOKEN` | Yes | Discord bot token |
| `OWNER_ID` | Yes | Discord user ID of the bot owner |
| `CLIENT_ID` | Yes | Discord application client ID |
| `DASH_CLIENT_ID` | Yes | Discord OAuth2 client ID for dashboard |
| `DASH_CLIENT_SECRET` | Yes | Discord OAuth2 client secret for dashboard |
| `GLOBAL_ADMIN_ID` | Yes | Discord user ID with global admin access |
| `DASH_PORT` | No | Dashboard port (default: `2504`) |

## Startup Command

```bash
python main.py
```

## Volume Mounts

| Mount Path | Purpose |
|------------|---------|
| `/home/container/emerald_data` | Bot data directory (config, cog data, logs) |
| `/home/container/.local` | Python site-packages and lib cache |

## Installation Steps (Fresh Pterodactyl Egg)

1. **Create a new server** using the Python 3.11 egg.
2. **Upload** the Emerald Bot source code to `/home/container`.
3. **Create** `.env` from `.env.example` and fill in values.
4. **Run** the startup command. The `main.py` script will:
   - Install dependencies into `/home/container/.local`
   - Install Emerald Bot into the local environment
   - Start the bot and dashboard automatically.

## Known Issues and Optimizations

### Memory Limits (500 MB)
- Lavalink is **disabled by default**. Enable it only if you have >1 GB RAM.
- Use the JSON data driver (default). PostgreSQL/MySQL add ~30 MB overhead.
- The dashboard thread sleeps 30 seconds before starting to reduce startup contention.

### Python Paths
- `main.py` prepends `.local/lib/*/site-packages` to `sys.path`. Do not delete the `.local` directory.
- TagScript is pinned to v2.6.4 because v3.x has a broken regex rewrite.

### Discord Intents
- The bot requires **all Privileged Intents** (Presence, Members, Message Content).
- Enable these in the Discord Developer Portal before starting.

### Port Allocation
- Dashboard runs on `DASH_PORT` (default `2504`).
- Ensure this port is forwarded in the Pterodactyl allocation settings.
- RPC runs on `6133` internally; do not expose this to the internet.

### Logs
- Bot logs: `/home/container/emerald_data/core/logs/`
- Dashboard logs: `/home/container/reddash.log`
- Rotate logs regularly to avoid filling the 2 GB storage allocation.

### Updates
- Pull code changes, then run `python main.py` again. The script will reinstall only if the package is missing from `.local`.
- For version bumps, update the `version` in `pyproject.toml` and redeploy.
