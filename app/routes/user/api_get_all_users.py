from app.services import get_all_users_service
from fastapi import APIRouter, Depends
from app.db.get_db import get_db
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter()

@router.get("/get_all")
async def get_all_users(db: AsyncSession = Depends(get_db)):
  return await get_all_users_service(db)