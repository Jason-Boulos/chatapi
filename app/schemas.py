from datetime import datetime
from pydantic import BaseModel


# What the user SENDS when creating a message
# They only need to provide username and content
class MessageCreate(BaseModel):
    username: str
    content: str


# What the API SENDS BACK after creating or reading a message
# This includes the id and timestamp that the database generates
class MessageResponse(BaseModel):
    id: int
    username: str
    content: str
    created_at: datetime