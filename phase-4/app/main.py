from fastapi import FastAPI
from app.core.database import Base,engine
from app.router.user_router import router
from slowapi import Limiter
from slowapi.util import get_remote_address

app = FastAPI()


@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


limiter = Limiter(key_func=get_remote_address)
app.state.limiter = Limiter

app.include_router(router)
