from fastapi.responses import JSONResponse
from app.db.user_db import get_all_users_db
from sqlalchemy.ext.asyncio import AsyncSession

async def get_all_users_service(db: AsyncSession):
    try:
        users = await get_all_users_db(db)
        return {"success": True, "data": users}
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})   