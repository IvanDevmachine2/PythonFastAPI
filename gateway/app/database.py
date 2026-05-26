from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

# URL для подключения к PostgreSQL
DATABASE_URL = "postgresql+asyncpg://postgres:2z3x4c5v@localhost:5432/pythonfastapi"

# Движок SQLAlchemy — управляет пулом соединений
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # True — будет логировать все SQL-запросы (удобно для отладки)
    pool_size=10,  # базовый размер пула соединений
    max_overflow=20,  # дополнительных соединений сверх pool_size при пиковой нагрузке
)

# Фабрика сессий — будет создавать новые сессии для каждого запроса
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    """Базовый класс для всех ORM-моделей"""
    pass


async def get_db():
    """
    Зависимость FastAPI — генератор сессий.

    Для каждого HTTP-запроса создаётся новая сессия,
    а после завершения запроса — автоматически закрывается.
    """
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


async def create_tables():
    """Создаёт все таблицы в БД (если их ещё нет)"""
    async with engine.begin() as conn:
        from app.models import Base  # импорт здесь, чтобы избежать циклических импортов
        await conn.run_sync(Base.metadata.create_all)