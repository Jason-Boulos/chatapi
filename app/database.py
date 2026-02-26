import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

# Load the .env file so we can read DATABASE_URL
load_dotenv()

# Read the connection string from .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Create the "engine" — this is the connection to PostgreSQL
# Think of it as opening the phone line to the database
engine = create_async_engine(DATABASE_URL, echo=True)

# A "session" is one conversation with the database
# Each time you want to read/write data, you open a session, do your thing, then close it
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


# This function gives a session to each request, then closes it when done
async def get_db():
    async with SessionLocal() as session:
        yield session