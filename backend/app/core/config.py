from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    openai_api_key: str = Field(..., alias="OPENAI_API_KEY")
    openai_model_name: str = Field("gpt-4.1-mini", alias="OPENAI_MODEL_NAME")
    openai_embedding_model: str = Field("text-embedding-3-small", alias="OPENAI_EMBEDDING_MODEL")

    vector_store_backend: str = Field("chroma", alias="VECTOR_STORE_BACKEND")
    vector_store_dir: str = Field("./vector_store", alias="VECTOR_STORE_DIR")

    backend_host: str = Field("0.0.0.0", alias="BACKEND_HOST")
    backend_port: int = Field(8000, alias="BACKEND_PORT")
    frontend_origin: str = Field("http://localhost:5173", alias="FRONTEND_ORIGIN")

    max_chunk_size: int = Field(1000, alias="MAX_CHUNK_SIZE")
    chunk_overlap: int = Field(200, alias="CHUNK_OVERLAP")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

settings = Settings()
