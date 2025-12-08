from fastapi import FastAPI

from contextlib  import asynccontextmanager
from app.db.base import Base
from app.db.session import engine

from app.routes.auth.api_register import router as register_router
from app.routes.auth.api_login import router as login_router
from app.routes.user.api_get_all_users import router as get_all_users_router
from app.routes.user.api_get_user_by_id import router as get_user_by_id_router
from app.routes.user.api_update_user import router as update_user_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: initialize the database
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    # Shutdown: add any cleanup logic here if needed

app = FastAPI(lifespan=lifespan)

def create_app():
    # Register startup event to initialize the database
 
    app.include_router(register_router, prefix="/auth", tags=["auth"])
    app.include_router(login_router, prefix="/auth", tags=["auth"])
    app.include_router(get_all_users_router, prefix="/users", tags=["users"])
    app.include_router(get_user_by_id_router, prefix="/users", tags=["users"])
    app.include_router(update_user_router, prefix="/users", tags=["users"])


    return app