from app.schema.login_schema import LoginSchema
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.auth import login_user_service
from fastapi import APIRouter, Depends
from app.db.get_db import get_db

router = APIRouter()

@router.post("/login")
async def login_user(login_data: LoginSchema, db: AsyncSession = Depends(get_db)):
    return await login_user_service(login_data, db)