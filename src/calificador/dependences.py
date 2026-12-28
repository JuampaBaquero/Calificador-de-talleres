import sqlite3
from collections.abc import Generator

from src.calificador.db.connection import get_connection


def get_db() -> Generator[sqlite3.Connection, None, None]:
    conn: sqlite3.Connection = get_connection()
    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
