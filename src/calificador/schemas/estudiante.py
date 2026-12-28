from pydantic import BaseModel


class CursoCreate(BaseModel):
    nombre: str
    periodo: str
    profesor: str

class RespuestaImportacionCSV(BaseModel):
    curso_id: int
    total_procesados: int
    nuevos_estudiantes: int
    vinculados_curso: int
    errores: list[str]
