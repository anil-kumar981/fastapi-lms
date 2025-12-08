from app.schema.user_schema import UserBase
from app.services import update_user_service
from fastapi import APIRouter, Depends
from app.db.get_db import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()
    
@router.put("/update/{user_id}")
async def update_user(user_id: int, user_data: UserBase, db: AsyncSession = Depends(get_db)):
    return await update_user_service(user_id, user_data, db)