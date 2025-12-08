from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
import ssl

# SSL context for secure connection
ssl_context = ssl.create_default_context()
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE
# Create the engine
engine = create_async_engine(settings.DATABASE_URL,echo=True,connect_args={"ssl": ssl_context})


# Create Async Session factory
async_session = sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession  
)