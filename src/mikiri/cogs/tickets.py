import discord
from discord.ext import commands
from discord import app_commands

from mikiri.cogs.ids import (
    DEV_GUILD_ID,
    CREATE_TICKET_CHANNEL_ID, TICKET_STATUS_CHANNEL_ID,
    MODERATOR_ROLE_ID, STAFF_ROLE_ID
)

from mikiri.database import db_ops

# Tickets cog here
class Tickets(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # Command to create ticket
    @app_commands.command(name="create-ticket", description="Create a ticket")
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


    # Command to count number of tickets with status = "open"
    @app_commands.command(name="count-tickets", description="Count the number of open tickets")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def count_tickets(self, interaction:discord.Interaction):
        cnt = await db_ops.count_tickets()
        await interaction.response.send_message(f"Total number of opened tickets: {cnt}")


    # Gives a list of open tickets
    @app_commands.command(name="show-tickets", description="Gives a list of opened tickets")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def show_tickets(self, interaction:discord.Interaction, limit:int):

        if limit > 15:
            await interaction.response.send_message("Sorry, you can only see 15 tickets at a time.", ephemeral=True)
        else:
            response = await db_ops.recent_tickets(limit_value=limit, status="open")
            embed = discord.Embed(
                title="Recent opened tickets",
                color=discord.Color.purple(),
                description=response
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)

    # Gives a list of closed tickets
    @app_commands.command(name="show-closed-tickets", description="Gives a list of closed tickets")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def show_closed_tickets(self, interaction:discord.Interaction, limit:int):

        if limit > 15:
            await interaction.response.send_message("Sorry, you can only see 15 tickets at a time", ephemeral=True)
        else:
            response = await db_ops.recent_tickets(limit_value=limit, status="closed")
            if "closed!" in response:
                response = "All the closed tickets have been deleted!"
            embed = discord.Embed(
                title="Recent closed tickets",
                color=discord.Color.purple(),
                description=response
            )
            await interaction.response.send_message(embed=embed, ephemeral=True)


    # To view a the details of a single ticket.
    @app_commands.command(name="view-ticket", description="View the contents of a particular ticket.")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def view_ticket(self, interaction:discord.Interaction, ticket_id:int):

        ticket = await db_ops.fetch_ticket(id=ticket_id)
        if ticket is None:
            await interaction.response.send_message("Invalid ticket ID!", ephemeral=True)
        else:
            embed = discord.Embed(title=ticket.title, description=ticket.description, color=discord.Color.red())
            embed.add_field(name="Username", value=ticket.user.username, inline=False)
            embed.add_field(name="Display name", value=ticket.user.display_name, inline=False)
            embed.add_field(name="Created on", value=ticket.created_at, inline=False)
            embed.add_field(name="Status", value=ticket.status, inline=False)
            # embed.add_field(name="Closed on", value=ticket.closted_at, inline=False)
            # embed.add_field(name="Closed by", value=ticket.closed_by, inline=False)

            await interaction.response.send_message(
                embed=embed, ephemeral=True
            )

    # Command to close tickets.
    @app_commands.command(name="close-ticket", description="Close a ticket")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def close_ticket(self, interaction:discord.Interaction, ticket_id:int):
        
        res = await db_ops.close_ticket(id=ticket_id, closed_by=interaction.user.name)
        if not res:
            await interaction.response.send_message("Invalid ticket ID!")
        else:
            ticket = await db_ops.fetch_ticket(id=ticket_id)
            user = ticket.user
            display_name = user.display_name
            user = discord.utils.get(interaction.guild.members, display_name=display_name)
            status_channel = interaction.client.get_channel(TICKET_STATUS_CHANNEL_ID)

            await status_channel.send(f"{user.mention} Your ticket has been closed by {interaction.user.name}")
            await interaction.response.send_message(content="Successfully closed the ticket!", ephemeral=True)

    
    # Command to delete a closed ticket
    @app_commands.command(name="delete-closed-ticket", description="Delete a closed ticket")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def delete_closed_ticket(self, interaction:discord.Interaction, ticket_id:int):
        
        res = await db_ops.delete_ticket(id=ticket_id)
        if not res:
            await interaction.response.send_message("Invalid ticket ID or you are trying to delete a ticket with status as open. You can only delete closed tickets.", ephemeral=True)
        else:
            await interaction.response.send_message(f"Successfully deleted the ticket with ticket ID - {ticket_id}", ephemeral=True)
        

    # Command to send the instruction text in ticket channel
    @app_commands.command(name="setup", description="Sends the instruction channel to the particular channel.")
    @app_commands.guilds(discord.Object(DEV_GUILD_ID))
    @app_commands.checks.has_any_role(MODERATOR_ROLE_ID, STAFF_ROLE_ID)
    async def help_message(self, interaction:discord.Interaction):

        # interaction.client returns an object which refers to our bot.
        channel = interaction.client.get_channel(CREATE_TICKET_CHANNEL_ID)
        embed = discord.Embed(title="How to create a ticket?", description="Use /create-ticket command to create a ticket!")
        await channel.send(embed=embed)

        response = f"Setup complete. Check the {channel.name} channel."
        await interaction.response.send_message(content=response, ephemeral=True)


async def setup(bot):
    await bot.add_cog(Tickets(bot))

