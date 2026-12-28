from fastapi import APIRouter

from src.calificador.api.v1.cursos import router

master_router: APIRouter = APIRouter(prefix = '/api')
master_router.include_router(router)
