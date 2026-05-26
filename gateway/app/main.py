from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Выполняется при запуске и остановке приложения"""
    # Действия при запуске
    await create_tables()
    print("Таблицы созданы (если их не было)")

    yield  # здесь приложение работает

    # Действия при остановке (пока пусто)
    print("Приложение остановлено")


app = FastAPI(
    title="Order Gateway",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/")
async def root():
    return {"message": "Order System API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}