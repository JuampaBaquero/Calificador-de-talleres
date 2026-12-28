from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Claves(BaseSettings):
    app_name: str = 'Calificador API'
    database_url: str = 'sqlite:///./calificaciones.db'
    data_dir: Path = Path('data')

    model_config = SettingsConfigDict(env_file = '.env', env_file_encoding = 'utf-8')

    @property
    def db_path(self) -> Path:
        return self.data_dir / 'talleres.db'

claves: Claves = Claves()
