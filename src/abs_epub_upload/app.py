"""Main application entry point for the EPUB Upload & Validator Microservice."""

import logging
import os
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.abs_epub_upload.config import settings
from src.abs_epub_upload.routes import router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="EPUB Upload & Validator",
    description="A microservice for uploading and validating EPUB files",
    version="0.1.0",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, you might want to restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include router
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Initialize the application on startup."""
    logger.info("Starting EPUB Upload & Validator Microservice")
    
    # Ensure upload directories exist
    os.makedirs(settings.upload_dir, exist_ok=True)
    os.makedirs(settings.incoming_dir, exist_ok=True)
    
    logger.info(f"Upload directory: {settings.upload_dir}")
    logger.info(f"Temporary directory: {settings.incoming_dir}")
    
    # Log configuration
    if settings.max_file_size_bytes:
        logger.info(f"Maximum file size: {settings.MAX_FILE_SIZE} ({settings.max_file_size_bytes} bytes)")
    else:
        logger.info("No maximum file size set")
    
    if settings.API_TOKEN:
        logger.info("API authentication enabled")
    else:
        logger.warning("API authentication disabled")
    
    if all([settings.ABS_URL, settings.ABS_TOKEN, settings.ABS_LIBRARY_ID]):
        logger.info(f"Audiobookshelf integration enabled: {settings.ABS_URL}")
        if settings.ABS_FORCE_RESCAN:
            logger.info("Force rescan enabled")
    else:
        logger.info("Audiobookshelf integration disabled")


def main():
    """Run the application using Uvicorn."""
    uvicorn.run(
        "src.abs_epub_upload.app:app",
        host="0.0.0.0",
        port=8080,
        reload=False,
    )


if __name__ == "__main__":
    main()
