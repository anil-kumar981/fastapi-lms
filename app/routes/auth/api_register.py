from fastapi import APIRouter, Depends
from app.db.get_db import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.schema.user_schema import UserBase
from app.services.auth import register_user_service

router = APIRouter()

@router.post("/register")
async def register_user(create_user: UserBase, db: AsyncSession = Depends(get_db)):
    return await register_user_service(create_user, db)