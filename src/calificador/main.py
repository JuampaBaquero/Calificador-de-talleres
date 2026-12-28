from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.calificador.api.router import master_router
from src.calificador.db.connection import init_db


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    print("Iniciando servidor...")
    init_db()
    yield
    print("Apagando servidor...")

app: FastAPI = FastAPI(
    title = 'calificador',
    version = '1.0',
    lifespan = lifespan
)

app.include_router(master_router)
