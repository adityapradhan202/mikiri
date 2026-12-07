import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
from mikiri.cogs.ids import DEV_GUILD_ID


load_dotenv()

TOKEN = os.getenv("TOKEN")

class MikiriBot(commands.Bot):

    def __init__(self):

        intents = discord.Intents.default()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):

        await self.load_extension("mikiri.cogs.tickets")
        await self.tree.sync(guild=discord.Object(DEV_GUILD_ID)) # sync slash commands to dev server only, for no
        print("Bot setup completed!")

    async def on_ready(self):
        print(f"Logged in as {self.user}")


bot = MikiriBot()


def main() -> None:
    print("Starting the bot!")
    bot.run(TOKEN)




