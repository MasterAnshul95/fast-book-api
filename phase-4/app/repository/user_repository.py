from sqlalchemy.future import select
from app.model.user_model import User
import json
from app.core.redis import redis_client

async def create_user(db,data):
    user = User(
        username = data.username,
        email = data.email
    )

    db.add(user)
    await db.commit()
    await db.refresh(user)
    redis_client.delete("users")
    
    return user

async def get_users(db):
    cached = redis_client.get("users")
    if cached:
        return json.load(cached)
    
    result = await db.execute(select(User))
    users = result.scalars().all()

    redis_client.set("users",json.dumps([
        {"id":u.id,"username":u.username,"email":u.email}
        for u in users
    ]),ex = 60)

    return users

def send_email():
    print ("Email sent")