from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "csc"
   
    Backend_URL: str
    Frontend_URL: str

    #database
    DATABASE_URL: str

    # add variable of Security key
    SECURITY_JWT_KEY: str

    # email variable smtp
    MAIL_USER:str
    MAIL_PASS: str
    MAIL_HOST: str
    MAIL_PORT: str
    MAIL_FROM: str

    DELIVERY_PERSON_EMAIL:str



    # load config from .env file
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
        )

settings = Settings()
