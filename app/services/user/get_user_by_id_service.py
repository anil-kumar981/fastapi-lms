from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.user_db import get_user_by_id_db

async def get_user_by_id_service(user_id: int, db: AsyncSession):
    try:
        if not isinstance(user_id, int) or user_id <= 0:
            return JSONResponse(content={"error": "Invalid user ID"}, status_code=400)
        result = await get_user_by_id_db(user_id, db)
        if not result:
            return JSONResponse( status_code=404, content={"error": "User not found"})
        return {"success": True, "data": result}
    except Exception:
        return JSONResponse(content={"error": "An error occurred while retrieving the user"}, status_code=500)