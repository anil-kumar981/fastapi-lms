from fastapi.responses import JSONResponse
from app.db.user_db.get_user_by_email import get_user_by_email_db
from app.schema.user_schema import UserBase
from passlib.context import CryptContext
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import create_user_db

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def register_user_service(create_user: UserBase,db: AsyncSession):
    try:
        existing_user = await get_user_by_email_db(create_user.email, db)
        if existing_user:
            return JSONResponse(status_code=400, content={"success": False, "message": "Email already registered"})
        hashed_password = pwd_context.hash(create_user.password)
        create_user.password = hashed_password
        result = await create_user_db(create_user, db)
        return {"success": True,"message":"User registered successfully", "data": result}
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})

