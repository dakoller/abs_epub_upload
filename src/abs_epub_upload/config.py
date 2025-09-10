"""Configuration settings for the EPUB Upload & Validator Microservice."""

import os
import re
from pathlib import Path
from typing import Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # File upload settings
    UPLOAD_DIR: str = Field(default="/ebooks", description="Target directory for validated EPUBs")
    MAX_FILE_SIZE: Optional[str] = Field(
        default=None, description="Maximum file size (e.g., '50MB')"
    )
    
    # Authentication settings
    API_TOKEN: Optional[str] = Field(
        default=None, description="Bearer token for API authentication"
    )
    
    # Audiobookshelf integration settings
    ABS_URL: Optional[str] = Field(
        default=None, description="Audiobookshelf base URL (e.g., 'http://abs.local:13378')"
    )
    ABS_TOKEN: Optional[str] = Field(
        default=None, description="Audiobookshelf API Bearer token"
    )
    ABS_LIBRARY_ID: Optional[str] = Field(
        default=None, description="Target Audiobookshelf library ID"
    )
    ABS_FORCE_RESCAN: bool = Field(
        default=False, description="Force full rescan if True"
    )
    
    # Derived settings
    max_file_size_bytes: Optional[int] = None
    incoming_dir: Path = None
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    @field_validator("MAX_FILE_SIZE")
    def parse_max_file_size(cls, v: Optional[str]) -> Optional[str]:
        """Parse MAX_FILE_SIZE into bytes and store in max_file_size_bytes."""
        if not v:
            return None
            
        units = {
            "B": 1,
            "KB": 1024,
            "MB": 1024 * 1024,
            "GB": 1024 * 1024 * 1024,
        }
        
        pattern = r"^(\d+)([A-Za-z]+)$"
        match = re.match(pattern, v)
        
        if not match:
            raise ValueError(f"Invalid file size format: {v}. Expected format: '50MB'")
            
        size, unit = match.groups()
        unit = unit.upper()
        
        if unit not in units:
            raise ValueError(f"Invalid unit: {unit}. Expected one of: {', '.join(units.keys())}")
            
        return v
    
    def model_post_init(self, __context) -> None:
        """Initialize derived settings after validation."""
        # Parse MAX_FILE_SIZE into bytes
        if self.MAX_FILE_SIZE:
            units = {
                "B": 1,
                "KB": 1024,
                "MB": 1024 * 1024,
                "GB": 1024 * 1024 * 1024,
            }
            
            pattern = r"^(\d+)([A-Za-z]+)$"
            match = re.match(pattern, self.MAX_FILE_SIZE)
            size, unit = match.groups()
            unit = unit.upper()
            
            self.max_file_size_bytes = int(size) * units[unit]
        
        # Create upload directory path objects
        self.upload_dir = Path(self.UPLOAD_DIR)
        self.incoming_dir = self.upload_dir / ".incoming"
        
        # Create directories if they don't exist
        os.makedirs(self.upload_dir, exist_ok=True)
        os.makedirs(self.incoming_dir, exist_ok=True)


# Create a global settings instance
settings = Settings()
