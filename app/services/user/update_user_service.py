from app.schema.user_schema import UserBase
from app.db import update_user_db
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

async def update_user_service(user_id: int, user_data: UserBase, db: AsyncSession):
    try:
        if not isinstance(user_id, int) or user_id <= 0:
            return JSONResponse(status_code=400, content={"success": False, "error": "Invalid user ID"})
        
        updated_user = await update_user_db(user_id, user_data, db)

        if updated_user:
            return {"success": True, "data": updated_user}
        else:
            return JSONResponse(status_code=404, content={"success": False, "error": "User not found"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"success": False, "error": str(e)})