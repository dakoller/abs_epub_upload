"""API routes for the EPUB Upload & Validator Microservice."""

import os
from typing import Dict, Optional

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from src.abs_epub_upload.auth import verify_token
from src.abs_epub_upload.audiobookshelf import trigger_library_scan
from src.abs_epub_upload.file_handlers import move_file_to_library, save_upload_file

# Create router
router = APIRouter()


@router.post("/upload")
async def upload_epub(
    file: UploadFile = File(...),
    authenticated: bool = Depends(verify_token),
) -> Dict:
    """
    Upload and validate an EPUB file.
    
    Args:
        file: The EPUB file to upload
        authenticated: Authentication dependency
        
    Returns:
        JSON response with upload status
    """
    # Check file extension
    if not file.filename.lower().endswith('.epub'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="File must have .epub extension",
        )
    
    # Save the uploaded file to the temporary directory
    success, message, temp_file_path = await save_upload_file(file)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message,
        )
    
    # Move the file to the library directory
    success, message, final_path = move_file_to_library(temp_file_path, file.filename)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=message,
        )
    
    # Trigger Audiobookshelf library scan if configured
    abs_success, abs_message = await trigger_library_scan()
    
    # Return success response
    return {
        "status": "success",
        "filename": os.path.basename(final_path),
        "bytes": os.path.getsize(final_path),
        "path": str(final_path),
        "abs_rescan": {
            "success": abs_success,
            "message": abs_message,
        },
    }


@router.get("/health")
async def health_check() -> Dict:
    """
    Health check endpoint.
    
    Returns:
        JSON response with status
    """
    return {"status": "ok"}
