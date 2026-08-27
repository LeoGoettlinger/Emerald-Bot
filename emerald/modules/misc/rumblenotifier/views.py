import discord

from emerald.core import commands
from emerald.core.i18n import Translator
from emerald.core.utils.chat_formatting import box

_: Translator = Translator("RumbleNotifier", __file__)


class RumbleNotifierView(discord.ui.View):
    def __init__(self, module: commands.Module) -> None:
        super().__init__(timeout=None)
        self.module: commands.Module = module

        self.unsubscribe.label = _("Unsubscribe")
        self.subscribe.label = _("Subscribe")

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if (
            await self.module.bot.module_disabled_in_guild(module=self.module, guild=interaction.guild)
            or not await self.module.bot.allowed_by_whitelist_blacklist(who=interaction.user)
            or not await self.module.config.guild(interaction.guild).enabled()
            or not (channels_ids := await self.module.config.guild(interaction.guild).channels())
            or (
                interaction.channel.id not in channels_ids
                and interaction.channel.category_id not in channels_ids
            )
            or (role_id := await self.module.config.guild(interaction.guild).role()) is None
            or (role := interaction.guild.get_role(role_id)) is None
            or not await self.module.config.guild(interaction.guild).subscribing()
        ):
            await interaction.response.send_message(
                _("You are not allowed to use this interaction."),
                ephemeral=True,
            )
            return False
        if not (
            interaction.guild.me.guild_permissions.manage_roles
            and role.is_assignable()
            and role < interaction.guild.me.top_role
        ):
            await interaction.response.send_message(
                _(
                    "I don't have the required permissions to assign the role. Please contact an administrator.",
                ),
            )
            return False
        return True

    @discord.ui.button(
        emoji="✖️",
        label="Unsubscribe",
        style=discord.ButtonStyle.danger,
        custom_id="RumbleNotifier_unsubscribe",
    )
    async def unsubscribe(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ) -> None:
        await interaction.response.defer(ephemeral=True, thinking=True)
        role_id = await self.module.config.guild(interaction.guild).role()
        role = interaction.guild.get_role(role_id)
        if role not in interaction.user.roles:
            await interaction.followup.send(
                _("You are already unsubscribed from the Rumble notifications."),
                ephemeral=True,
            )
            return
        try:
            await interaction.user.remove_roles(role)
        except discord.HTTPException as e:
            await interaction.followup.send(
                _(
                    "An error occurred while trying to remove the role. Please contact an administrator.\n",
                )
                + box(str(e), lang="py"),
            )
        await interaction.followup.send(
            _("You have been removed from the Rumble notifications."),
            ephemeral=True,
        )

    @discord.ui.button(
        emoji="⚔️",
        label="Subscribe",
        style=discord.ButtonStyle.success,
        custom_id="RumbleNotifier_subscribe",
    )
    async def subscribe(self, interaction: discord.Interaction, button: discord.ui.Button) -> None:
        await interaction.response.defer(ephemeral=True, thinking=True)
        role_id = await self.module.config.guild(interaction.guild).role()
        role = interaction.guild.get_role(role_id)
        if role in interaction.user.roles:
            await interaction.followup.send(
                _("You are already subscribed to the Rumble notifications."),
                ephemeral=True,
            )
            return
        try:
            await interaction.user.add_roles(role)
        except discord.HTTPException as e:
            await interaction.followup.send(
                _(
                    "An error occurred while trying to add the role. Please contact an administrator.\n",
                )
                + box(str(e), lang="py"),
            )
        await interaction.followup.send(
            _("You have been added to the Rumble notifications."),
            ephemeral=True,
        )
