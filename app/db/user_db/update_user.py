from app.models.user import User
from app.schema.user_schema import UserBase
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

async def update_user_db(user_id: int, user_data: UserBase, db: AsyncSession):
    user = await db.execute(select(User).filter(User.id == user_id)).scalar_one_or_none()
    if user:
        for key, value in user_data.items():
            setattr(user, key, value)
        await db.commit()
        await db.refresh(user)
    return user