from app.repository import user_repository

async def create_user(db,data):
    return await user_repository.create_user(db,data)

async def get_users(db):
    return await user_repository.get_users(db)

def send_email():
    return user_repository.send_email()