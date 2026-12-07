import discord
from discord.ext import commands
from discord import app_commands

from mikiri.cogs.ids import DEV_GUILD_ID
from mikiri.cogs.ids import CREATE_TICKET_CHANNEL_ID, TICKET_STATUS_CHANNEL_ID



from mikiri.database import db_ops


# Tickets cog here
class Tickets(commands.Cog):
    def __init__(self, bot):
        self.bot = bot


    @app_commands.command(name="create-ticket")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    async def create_ticket(self, interaction:discord.Interaction, title:str, description:str):

        username = interaction.user.name
        display_name = interaction.user.display_name
        await db_ops.add_ticket(
            username=username,
            display_name=display_name,
            title=title,
            description=description
        )

        status_channel = interaction.client.get_channel(TICKET_STATUS_CHANNEL_ID)
        await status_channel.send(f"{interaction.user.mention} - successfully opened a ticket! We'll notify you shortly.")
        await interaction.response.send_message(f"Opened a ticket!", ephemeral=True)


    # command to send the instruction text in ticket channel
    @app_commands.command(name="setup")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    async def help_message(self, interaction:discord.Interaction):

        # interaction.client returns an object which refers to our bot.
        channel = interaction.client.get_channel(CREATE_TICKET_CHANNEL_ID)
        embed = discord.Embed(title="How to create a ticket?", description="Use /create-ticket command to create a ticket!")
        await channel.send(embed=embed)

        response = f"Setup complete. Check the {channel.name} channel."
        await interaction.response.send_message(content=response, ephemeral=True)


    # just a test command
    @app_commands.command(name="test")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    async def test(self, interaction:discord.Interaction):

        await interaction.response.send_message("It is working!")


async def setup(bot):
    await bot.add_cog(Tickets(bot))

