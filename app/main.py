from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import chat

app = FastAPI()

# Plug the chat router into the main app
# Now all routes from chat.py are part of your API
app.include_router(chat.router)


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tables created!")


@app.get("/health")
def health_check():
    return {"status": "alive", "message": "API is running"}