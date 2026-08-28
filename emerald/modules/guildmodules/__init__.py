"""Guild module management slash commands."""
from __future__ import annotations

import discord
from discord import app_commands
from discord.app_commands import checks as app_commands_checks
from discord.ext import commands

from emerald.core._cog_manager import GUILD_MODULES


class GuildModulesGroup(app_commands.Group, name="guildmodules", description="Manage modules for this guild"):
    """Guild module management slash commands."""

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.guild is None:
            await interaction.response.send_message("This command can only be used in a guild.", ephemeral=True)
            return False
        return True


@guildmodules_group.command(name="enable")
@app_commands_checks.has_permissions(administrator=True)
async def guildmodules_enable(interaction: discord.Interaction, module_name: str):
    """Enable a module in this guild."""
    cache = interaction.client._disabled_cog_cache
    await cache.default_enable(module_name)
    await interaction.response.send_message(f"Module {module_name} enabled in this guild.")


@guildmodules_group.command(name="disable")
@app_commands_checks.has_permissions(administrator=True)
async def guildmodules_disable(interaction: discord.Interaction, module_name: str):
    """Disable a module in this guild."""
    cache = interaction.client._disabled_cog_cache
    await cache.default_disable(module_name)
    await cache.disable_cog_in_guild(module_name, interaction.guild.id)
    await interaction.response.send_message(f"Module {module_name} disabled in this guild.")


@guildmodules_group.command(name="list")
@app_commands_checks.has_permissions(administrator=True)
async def guildmodules_list(interaction: discord.Interaction):
    """List all modules and their status in this guild."""
    cache = interaction.client._disabled_cog_cache
    
    enabled = []
    disabled = []
    for mod in sorted(GUILD_MODULES):
        is_disabled = await cache.cog_disabled_in_guild(mod, interaction.guild.id)
        if is_disabled:
            disabled.append(mod)
        else:
            enabled.append(mod)
    
    msg = f"**Enabled modules:**\n{', '.join(enabled) or 'None'}\n\n**Disabled modules:**\n{', '.join(disabled) or 'None'}"
    await interaction.response.send_message(msg)


async def setup(bot):
    bot.tree.add_command(guildmodules_group)
