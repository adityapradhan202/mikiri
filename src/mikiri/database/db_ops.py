from sqlalchemy import select
from sqlalchemy.orm import selectinload

from mikiri.database.models import User, Ticket
from mikiri.database.models import Session, engine

from datetime import datetime, timezone


async def user_exists(username:str) -> User:
    async with Session() as session:

        stmnt = select(User).where(User.username == username)
        res = await session.execute(stmnt)
        user = res.scalars().first()

        return user


async def add_ticket(username:str, display_name:str, title:str, description:str):
    async with Session() as session:

        ticket = Ticket()

        user = await user_exists(username=username)

        # understand the if else logic.
        # if I dont use this logic then same user will be created two times in the user table.
        if user is None:
            user = User()
            user.username = username
            user.display_name = display_name
            ticket.user = user
        else:
            ticket.user_id = user.id

        ticket.title = title
        ticket.description = description
        ticket.created_at = datetime.now(timezone.utc).date()
        session.add(ticket)

        await session.commit()


async def recent_tickets(limit_value:int, status:str):

    # status parameter is either closed or open
    async with Session() as session:
        stmt = (
            select(Ticket).where(Ticket.status == status) # Must check for open status
            .options(selectinload(Ticket.user)) # selectinload uses eager load, loads the related objects ufront rather than waiting for us to access them
            .order_by(Ticket.id.desc())
            .limit(limit_value)
        )

        result = await session.execute(stmt)
        tickets = result.scalars()

        message = ""

        for ticket in tickets:
            message += f"Ticket ID - {ticket.id}\n"
            message += f"Username: {ticket.user.username}\n"
            message += f"Ticket title: {ticket.title}\n"
            message += f"Status: {ticket.status}\n\n"
        if message == "":
            return "All the tickets have been closed!"
        return message


async def count_tickets():
    async with Session() as session:

        stmnt = select(Ticket).where(Ticket.status == "open")
        res = await session.execute(stmnt)
        count = len(list(res.scalars()))
        return count


async def fetch_ticket(id:int):
    async with Session() as session:

        stmnt = select(Ticket).where(Ticket.id == id).options(selectinload(Ticket.user))
        res = await session.execute(stmnt)
        ticket = res.scalars().first()

        return ticket

# Change status
async def close_ticket(id:int, closed_by:str) -> bool:
    async with Session() as session:

        ticket = await session.get(Ticket, id) # To get the ticket object within this session, so that we can update.
        if ticket is None:
            return False

        ticket.status = "closed"
        ticket.closted_at = datetime.now(timezone.utc).date()
        ticket.closed_by = closed_by
        await session.commit()
        return True

# Delete a ticket
# But also this function deletes the ticket only if it is a closed ticket
async def delete_ticket(id:int) -> bool:
    async with Session() as session:
        ticket = await fetch_ticket(id=id)
        if ticket is None:
            return False
        if ticket.status == "open":
            return False
        
        await session.delete(ticket)
        await session.commit()
        return True



async def test_db_ops():

    t = await fetch_ticket(2)
    print(t.title)
    print(t.description)
    await engine.dispose()


if __name__ == "__main__":


    import asyncio
    asyncio.run(test_db_ops())

