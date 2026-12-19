from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    football_data_token: str = ""
    football_data_base_url: str = "https://api.football-data.org/v4"
    min_odds: float = 1.80
    max_odds: float = 2.20
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
