from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

import os
import dotenv
import asyncio

dotenv.load_dotenv()
# Getting DB creads from .env file

USERNAME=os.getenv("DB_USERNAME")
PASSWORD=os.getenv("DB_PASSWORD")
HOST=os.getenv("DB_HOST")
DATABASE=os.getenv("DB_NAME")
PORT=os.getenv("DB_PORT")

class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username:Mapped[str] = mapped_column(String(50))
    display_name:Mapped[str] = mapped_column(String(50), nullable=False)

    # python-side door here
    # so that I can do user.tickets
    tickets:Mapped[list["Ticket"]] = relationship(back_populates="user")
    
class Ticket(Base):
    __tablename__ = "tickets"

    id:Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title:Mapped[str] = mapped_column(String(100))
    description:Mapped[str] = mapped_column(Text())
    created_at:Mapped[str] = mapped_column(String(25))
    status:Mapped[str] = mapped_column(String(10), default="open")
    closted_at:Mapped[str] = mapped_column(String(25), nullable=True)
    closed_by:Mapped[str] = mapped_column(String(50), nullable=True) # Keep username here

    # Foreign key resides on the many side
    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"))


    # python-side door this side
    user:Mapped["User"] = relationship(back_populates="tickets")


# Setting up connection
url = URL.create(
    drivername="mysql+aiomysql",
    username=USERNAME,
    password=PASSWORD,
    host=HOST,
    port=PORT,
    database=DATABASE
)

engine = create_async_engine(url=url)
Session = async_sessionmaker(bind=engine)


# Function to create table
async def create_tables():

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created!")

async def main():

    await create_tables()
    await engine.dispose()

if __name__ == "__main__":
    # Run this file directly doing uv run python -m mikiri.database.models to create tables in database

    
    asyncio.run(main())




