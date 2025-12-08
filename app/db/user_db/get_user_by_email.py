from sqlalchemy import select
from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession

async def get_user_by_email_db(email: str, db: AsyncSession):
    user = await db.execute(select(User).filter(User.email == email))
    return user.scalar_one_or_none()