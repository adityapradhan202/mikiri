import discord
from discord.ext import commands
import os
from discord import app_commands
from dotenv import load_dotenv
from mikiri.cogs.ids import DEV_GUILD_ID


load_dotenv()

TOKEN = os.getenv("TOKEN")

class MikiriBot(commands.Bot):

    def __init__(self):

        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):

        await self.load_extension("mikiri.cogs.tickets")
        await self.load_extension("mikiri.cogs.logs")
        await self.tree.sync(guild=discord.Object(DEV_GUILD_ID)) # sync slash commands to dev server only, for no
        print("Bot setup completed!")

    async def on_ready(self):
        print(f"Logged in as {self.user}")


bot = MikiriBot()



# Globall command error handler for handling missing role error.
# function name is on_app_command_error, not on_command_error because slash commands come under app_commands
@bot.tree.error
async def on_app_command_error(
    interaction: discord.Interaction,
    error: app_commands.AppCommandError
):
    if isinstance(error, app_commands.MissingAnyRole):
        await interaction.response.send_message(
            "You don't have the required roles to use this command.",
            ephemeral=True
        )
    else:
        print(type(error), error)





def main() -> None:
    print("Starting the bot!")
    bot.run(TOKEN)




