from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

async def get_all_users_db(db: AsyncSession):
    result = await db.execute(select(User))
    return result.scalars().all()