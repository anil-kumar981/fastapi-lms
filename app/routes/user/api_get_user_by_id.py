from app.services import get_user_by_id_service
from fastapi import APIRouter, Depends
from app.db.get_db import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.get("/get/{user_id}")
async def get_user_by_id(user_id: int, db: AsyncSession = Depends(get_db)):
    return await get_user_by_id_service(user_id, db)

