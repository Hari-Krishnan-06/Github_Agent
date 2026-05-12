import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    """
    Configuration settings for the GitHub Cleaner Agent.
    Pydantic automatically loads these from your .env file.
    """
    
    # API Keys
    google_api_key: str = Field(..., alias="GOOGLE_API_KEY")
    github_token: str = Field(..., alias="GITHUB_TOKEN")
    
    # Model Selection
    # Defaulting to Gemini 1.5 Pro for its superior reasoning in risky tasks
    gemini_model: str = Field("gemini-1.5-flash", alias="GEMINI_MODEL_NAME")
    
    # Environment Control
    # Set this to 'production' in your .env only when ready to delete for real
    environment: str = Field("development", alias="ENVIRONMENT")

    # Path for the LangGraph persistence database
    memory_db_path: str = "memory/checkpointer.db"

    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"  # Ignores extra fields in .env not defined here
    )

# Instantiate the settings object to be imported by other files
settings = Settings()