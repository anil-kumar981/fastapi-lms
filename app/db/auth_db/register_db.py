from app.models.user import User
from app.schema.user_schema import UserBase
from sqlalchemy.ext.asyncio import AsyncSession

async def create_user_db(user_data: UserBase, db: AsyncSession):
    data= User(
        username=user_data.username,
        email=user_data.email,
        password_hash=user_data.password,
        role=user_data.role
    )
    db.add(data)
    await db.commit()
    await db.refresh(data)
    return data