from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Generator

from app.core.config import settings


class DatabaseManager:
    def __init__(self):
        # Convert async URL to sync URL for synchronous operations
        sync_db_url = settings.SQLALCHEMY_DATABASE_URI.replace("+asyncpg", "")
        
        # Async engine for async operations
        self.async_engine = create_async_engine(
            settings.SQLALCHEMY_DATABASE_URI,
            echo=False,
            future=True,
            pool_pre_ping=True,
            pool_size=20,
            max_overflow=10
        )
        
        # Sync engine for regular operations
        self.sync_engine = create_engine(
            sync_db_url,
            echo=False,
            pool_pre_ping=True,
            pool_size=20,
            max_overflow=10
        )
        
        self.async_session = async_sessionmaker(
            self.async_engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autocommit=False,
            autoflush=False
        )
        
        self.sync_session = sessionmaker(
            bind=self.sync_engine,
            autocommit=False,
            autoflush=False
        )
        
        self.Base = declarative_base()

    @asynccontextmanager
    async def get_session(self) -> AsyncGenerator[AsyncSession, None]:
        """Get a database session with proper cleanup."""
        async with self.async_session() as session:
            try:
                yield session
                await session.commit()
            except Exception:
                await session.rollback()
                raise
            finally:
                await session.close()

    def get_base(self):
        return self.Base

    def get_sync_session(self) -> Generator[Session, None, None]:
        """Get a synchronous database session with proper cleanup."""
        session = self.sync_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    async def close(self):
        """Close the database engines."""
        await self.async_engine.dispose()
        self.sync_engine.dispose()


# Create global database manager instance
db_manager = DatabaseManager()

# For backward compatibility, expose Base
Base = db_manager.get_base()

# Async dependency to get database session
async def get_async_db() -> AsyncGenerator[AsyncSession, None]:
    async with db_manager.get_session() as session:
        yield session

# Sync dependency to get database session
def get_sync_db() -> Generator[Session, None, None]:
    with db_manager.get_sync_session() as session:
        yield session