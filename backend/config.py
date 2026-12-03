from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
	model_config = SettingsConfigDict(
		env_file=Path(__file__).resolve().with_name(".env"),
		env_file_encoding="utf-8",
		extra="ignore",
		)

	LICHESS_TOKEN: str

def get_settings() -> Settings:
	return Settings()

settings = get_settings()