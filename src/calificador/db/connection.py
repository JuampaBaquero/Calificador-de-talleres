import sqlite3

from calificador.config import claves

DDL_SQL: str = '''
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS cursos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    periodo TEXT NOT NULL,
    profesor TEXT NOT NULL,
    creado_en DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo TEXT UNIQUE NOT NULL,
    nombre_completo TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS curso_estudiantes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    curso_id INTEGER NOT NULL,
    estudiante_id INTEGER NOT NULL,
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
    FOREIGN KEY (curso_id) REFERENCES cursos(id)
);

CREATE TABLE IF NOT EXISTS talleres (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    curso_id INTEGER NOT NULL,
    titulo TEXT,
    lenguaje_default TEXT NOT NULL,
    comando_default TEXT NOT NULL,
    ruta_enunciado_pdf TEXT,
    ruta_entregas TEXT,
    FOREIGN KEY (curso_id) REFERENCES cursos(id)
);

CREATE TABLE IF NOT EXISTS rubricas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    taller_id INTEGER,
    FOREIGN KEY (taller_id) REFERENCES talleres(id)
);

CREATE TABLE IF NOT EXISTS entregas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    taller_id INTEGER NOT NULL,
    estudiante_id INTEGER NOT NULL,
    nombre_original TEXT,
    ruta_entrega TEXT NOT NULL,
    estado TEXT NOT NULL,
    nota_final REAL,
    comentarios TEXT,
    calificado_en DATETIME,
    FOREIGN KEY (estudiante_id) REFERENCES estudiantes(id),
    FOREIGN KEY (taller_id) REFERENCES talleres(id)
);

CREATE TABLE IF NOT EXISTS desglose_rubrica (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    requisito TEXT NOT NULL,
    entrega_id INTEGER NOT NULL,
    rubrica_id INTEGER NOT NULL,
    puntaje_obtenido REAL NOT NULL,
    comentarios TEXT,
    FOREIGN KEY (rubrica_id) REFERENCES rubricas(id)
    FOREIGN KEY (entrega_id) REFERENCES entregas(id)
);

CREATE TABLE IF NOT EXISTS archivos_entrega (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    entrega_id INTEGER NOT NULL,
    nombre_archivo TEXT NOT NULL,
    ruta_relativa TEXT NOT NULL,
    extension TEXT NOT NULL,
    tamano INTEGER,
    FOREIGN KEY (entrega_id) REFERENCES entregas(id)
)
'''

def get_connection() -> sqlite3.Connection:
    claves.data_dir.mkdir(parents = True, exist_ok = True)
    conn: sqlite3.Connection = sqlite3.connect(claves.db_path, check_same_thread = False)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn

def init_db() -> None:
    with get_connection() as conn:
        conn.executescript(DDL_SQL)
