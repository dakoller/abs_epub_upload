"""File handling utilities for EPUB uploads."""

import os
import shutil
from pathlib import Path
from typing import BinaryIO, Tuple

import aiofiles
from fastapi import UploadFile

from src.abs_epub_upload.config import settings
from src.abs_epub_upload.validators import get_unique_filename, validate_epub_file


async def save_upload_file(upload_file: UploadFile) -> Tuple[bool, str, Path]:
    """
    Save an uploaded file to the temporary directory and validate it.
    
    Args:
        upload_file: The uploaded file from FastAPI
        
    Returns:
        Tuple of (success, message, file_path)
    """
    # Generate a temporary file path
    temp_file_path = settings.incoming_dir / upload_file.filename
    
    try:
        # Stream the file to disk
        async with aiofiles.open(temp_file_path, 'wb') as out_file:
            # Read and write in chunks to avoid loading the entire file into memory
            chunk_size = 1024 * 1024  # 1MB chunks
            while content := await upload_file.read(chunk_size):
                await out_file.write(content)
        
        # Check file size if max size is set
        if settings.max_file_size_bytes:
            file_size = os.path.getsize(temp_file_path)
            if file_size > settings.max_file_size_bytes:
                os.remove(temp_file_path)
                return False, f"File exceeds maximum size of {settings.MAX_FILE_SIZE}", None
        
        # Validate the EPUB file
        is_valid, error_message = validate_epub_file(temp_file_path)
        if not is_valid:
            os.remove(temp_file_path)
            return False, error_message, None
        
        return True, "File saved successfully", temp_file_path
    
    except Exception as e:
        # Clean up the temporary file if it exists
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
        
        return False, f"Error saving file: {str(e)}", None


def move_file_to_library(temp_file_path: Path, original_filename: str) -> Tuple[bool, str, Path]:
    """
    Move a validated file from the temporary directory to the library directory.
    
    Args:
        temp_file_path: Path to the temporary file
        original_filename: Original filename to use as a base
        
    Returns:
        Tuple of (success, message, final_path)
    """
    try:
        # Get a unique filename
        unique_filename = get_unique_filename(settings.upload_dir, original_filename)
        final_path = settings.upload_dir / unique_filename
        
        # Move the file atomically
        shutil.move(temp_file_path, final_path)
        
        return True, "File moved to library", final_path
    
    except Exception as e:
        # Clean up the temporary file if it exists
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)
        
        return False, f"Error moving file to library: {str(e)}", None
