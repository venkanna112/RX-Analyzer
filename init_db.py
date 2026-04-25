#!/usr/bin/env python3
"""
Initialize the database with SQLAlchemy models without migrations.
This script creates all tables in SQLite for development.
"""
import asyncio
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from app.db.base import Base
from app.models import Drug, Prescription, PrescriptionDrug, Interaction, AnalysisResult
from app.core.config import get_settings

async def init_db():
    """Create all tables in the database."""
    settings = get_settings()
    
    # Create async engine
    engine = create_async_engine(
        settings.database_url,
        echo=True,
        connect_args={"check_same_thread": False} if "sqlite" in settings.database_url else {}
    )
    
    # Create all tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    await engine.dispose()
    print("✓ Database initialized successfully!")

if __name__ == "__main__":
    asyncio.run(init_db())
