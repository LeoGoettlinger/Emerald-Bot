"""
Unified admin module combining multiple cogs.
"""

from discord.ext import commands


async def setup(bot):
    """Load all admin commands."""
    # Modules loaded: admin, downloader
