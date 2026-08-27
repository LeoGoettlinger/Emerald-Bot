from emerald.core import commands
from emerald.core.bot import Emerald


class DashboardIntegration:
    bot: Emerald

    @commands.Module.listener()
    async def on_dashboard_module_add(self, dashboard_module: commands.Module) -> None:
        if hasattr(self, "settings") and hasattr(self.settings, "commands_added"):
            await self.settings.commands_added.wait()
        dashboard_module.rpc.third_parties_handler.add_third_party(self)
