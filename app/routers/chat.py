from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models import Message
from app.schemas import MessageCreate, MessageResponse

# APIRouter is like a mini FastAPI app — it collects routes
# then we plug it into the main app later
router = APIRouter()


# POST /messages — save a new message to the database
@router.post("/messages", response_model=MessageResponse)
async def create_message(data: MessageCreate, db: AsyncSession = Depends(get_db)):
    # 1. Create a Message object from what the user sent
    new_message = Message(username=data.username, content=data.content)

    # 2. Add it to the session (like putting it in a shopping cart)
    db.add(new_message)

    # 3. Commit = actually save it to the database
    await db.commit()

    # 4. Refresh = reload from database to get the id and created_at
    await db.refresh(new_message)

    # 5. Return it
    return new_message


# GET /messages — read all messages from the database
@router.get("/messages", response_model=list[MessageResponse])
async def get_messages(db: AsyncSession = Depends(get_db)):
    # 1. Build a query: SELECT * FROM messages
    result = await db.execute(select(Message))

    # 2. Get all rows
    messages = result.scalars().all()

    # 3. Return them
    return messages