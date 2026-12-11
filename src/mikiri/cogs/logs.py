import discord
from discord.ext import commands
from discord import app_commands

from mikiri.cogs.ids import SECRET_LOGS_CHANNEL_ID

class Logs(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_message_edit(self, before:discord.Message, after:discord.Message):
        if before.author.bot:
            return
        if before.content == after.content:
            return

        secrets_channel = self.bot.get_channel(SECRET_LOGS_CHANNEL_ID)
        await secrets_channel.send(
            f"{before.author.name} edited a message:\nBefore: {before.content}\nAfter: {after.content}"
        )

    @commands.Cog.listener()
    async def on_message_delete(self, message:discord.Message):
        if message.author.bot:
            return

        secrets_channel = self.bot.get_channel(SECRET_LOGS_CHANNEL_ID)
        await secrets_channel.send(
            f"{message.author.name} deleted a message:\nContent: {message.content}"
        )

        

async def setup(bot):
    await bot.add_cog(Logs(bot))