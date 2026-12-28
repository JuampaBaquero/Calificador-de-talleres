import sqlite3

import pytest

from calificador.schemas.estudiante import CursoCreate
from calificador.services.estudiante_service import (
    crear_curso,
    importar_estudiantes_csv,
)


def test_crear_curso_normal(conn: sqlite3.Connection, curso_create: CursoCreate):
    id: int = crear_curso(datos = curso_create, db = conn)
    res = conn.execute('SELECT nombre, periodo, profesor FROM cursos WHERE id = ?;', (id,)).fetchone()
    curso_respuesta: CursoCreate = CursoCreate(
        nombre = res['nombre'],
        periodo = res['periodo'],
        profesor = res['profesor']
    )
    assert curso_respuesta == curso_create

def test_importar_estudiantes_csv(
    conn: sqlite3.Connection,
    csv_bytes: bytes,
    curso_create: CursoCreate
):
    crear_curso(datos = curso_create, db = conn)

    id: int = conn.execute('SELECT id FROM cursos WHERE nombre = ? AND periodo = ?;',
        (curso_create.nombre, curso_create.periodo)
    ).fetchone()['id']

    importar_estudiantes_csv(conn, id, csv_bytes)

    nombre_estudiante: str = conn.execute(
        'SELECT nombre_completo FROM estudiantes WHERE codigo = ?',
        (4829163,)
    ).fetchone()['nombre_completo']

    assert nombre_estudiante == 'JUAN PABLO RODRIGUEZ'
