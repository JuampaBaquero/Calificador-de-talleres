import sqlite3
from typing import Any

from fastapi import APIRouter, Depends, HTTPException, UploadFile

from src.calificador.dependences import get_db
from src.calificador.schemas.estudiante import CursoCreate, RespuestaImportacionCSV
from src.calificador.services.estudiante_service import (
    crear_curso,
    importar_estudiantes_csv,
)

router: APIRouter = APIRouter(prefix = '/curso', tags = ['cursos y estudiantes']) # las tablas que modifica

@router.post('/', status_code = 201)
def registrar_curso(
    datos: CursoCreate,
    db: sqlite3.Connection = Depends(get_db) # Esto le manda la conexión de una al método
) -> dict[str, Any]:
    curso_id = crear_curso(db, datos)
    return {'id': curso_id}

@router.post('/{curso_id}/estudiantes/csv', response_model = RespuestaImportacionCSV)
async def subir_csv_estudiantes(
    curso_id: int,
    archivo: UploadFile,
    db: sqlite3.Connection = Depends(get_db)
) -> RespuestaImportacionCSV:
    curso = db.execute('SELECT id FROM cursos WHERE id = ?', (curso_id,)).fetchone()
    if curso is None:
        raise HTTPException(status_code = 404, detail = 'No se pudo encontrar el curso de la base de datos')

    contenido = await archivo.read()
    return importar_estudiantes_csv(contenido = contenido, db = db, id_curso = curso_id)
