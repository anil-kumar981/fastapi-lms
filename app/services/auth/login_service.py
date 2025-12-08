from fastapi.responses import JSONResponse
from app.schema.login_schema import LoginSchema
from app.db import get_user_by_email_db
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def login_user_service(login_data: LoginSchema, db: AsyncSession):
    try:
        user = await get_user_by_email_db(login_data.email, db)
        if not user:
            return JSONResponse(status_code=404, content={"message": "User not found"})
        if pwd_context.verify(login_data.password, user.password_hash):
            return user
        else:
            return JSONResponse(status_code=401, content={"message": "Invalid password!"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": "Internal server error"})