from sqlalchemy import select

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




async def test_db_ops():

    # await add_ticket(username="crackedquack", display_name="quackhead", title="test-title", description="test-description")
    # await add_ticket(username="crackedquack", display_name="quackhead", title="new-title111", description="hueue1-1-1-1")
    await add_ticket(username="scythe", display_name="scythiee", title="mytitle", description="mydescription")
    await engine.dispose()


if __name__ == "__main__":


    import asyncio
    asyncio.run(test_db_ops())

