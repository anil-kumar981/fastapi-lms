from sqlalchemy.ext.asyncio import AsyncSession
from app.models.user import User
from sqlalchemy import select

async def get_user_by_id_db(user_id: int, db: AsyncSession):
    user = await db.execute(select(User).filter(User.id == user_id))
    return user.scalar_one_or_none()