"""Validators for EPUB files."""

import os
import zipfile
from pathlib import Path
from typing import Tuple


def validate_epub_file(file_path: Path) -> Tuple[bool, str]:
    """
    Validate that a file is a valid EPUB.
    
    Args:
        file_path: Path to the file to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check file extension
    if not str(file_path).lower().endswith('.epub'):
        return False, "File must have .epub extension"
    
    # Check that file exists
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    # Check that file is a valid ZIP
    try:
        with zipfile.ZipFile(file_path, 'r') as zip_ref:
            # Check for container.xml
            if 'META-INF/container.xml' not in zip_ref.namelist():
                return False, "Invalid EPUB: META-INF/container.xml not found"
                
            # Basic ZIP integrity check
            if zip_ref.testzip() is not None:
                return False, "Invalid ZIP file: failed integrity check"
    except zipfile.BadZipFile:
        return False, "Invalid ZIP file: not a valid ZIP archive"
    except Exception as e:
        return False, f"Error validating EPUB: {str(e)}"
    
    return True, ""


def sanitize_filename(filename: str) -> str:
    """
    Sanitize a filename to ensure it's safe for the filesystem.
    
    Args:
        filename: The original filename
        
    Returns:
        A sanitized filename
    """
    # Replace potentially problematic characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    
    # Ensure the filename still ends with .epub
    if not filename.lower().endswith('.epub'):
        filename = f"{filename}.epub"
    
    return filename


def get_unique_filename(directory: Path, filename: str) -> str:
    """
    Get a unique filename by adding a numeric suffix if needed.
    
    Args:
        directory: The directory where the file will be saved
        filename: The original filename
        
    Returns:
        A unique filename that doesn't exist in the directory
    """
    sanitized = sanitize_filename(filename)
    base_name, ext = os.path.splitext(sanitized)
    
    # Check if file already exists
    target_path = directory / sanitized
    counter = 1
    
    while target_path.exists():
        new_name = f"{base_name}_{counter}{ext}"
        target_path = directory / new_name
        counter += 1
    
    return target_path.name
