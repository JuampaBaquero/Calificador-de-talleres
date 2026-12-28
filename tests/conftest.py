import sqlite3
from pathlib import Path

from calificador.schemas.estudiante import CursoCreate
import pytest
from fastapi.testclient import TestClient

from calificador.db.connection import DDL_SQL
from calificador.dependences import get_db
from calificador.main import app


@pytest.fixture
def conn():
    c: sqlite3.Connection = sqlite3.Connection(':memory:', check_same_thread = False)
    c.execute('PRAGMA foreign_keys = ON;')
    c.row_factory = sqlite3.Row
    c.executescript(DDL_SQL)
    yield c
    c.close()

@pytest.fixture
def client(conn):
    def override_get_db():
        yield conn

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as tc:
        yield tc

    app.dependency_overrides.clear()

@pytest.fixture
def csv_bytes() -> bytes:
    ruta: Path = Path(__file__).parent / 'data' / 'test_estudiantes.csv'
    return ruta.read_bytes()

@pytest.fixture
def curso_create() -> CursoCreate:
    return CursoCreate(
        nombre = 'Programación Avanzada',
        periodo = '2630',
        profesor = 'Angello Jaimes'
    )
