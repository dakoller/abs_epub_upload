"""Integration with Audiobookshelf API."""

import logging
from typing import Dict, Optional, Tuple

import httpx

from src.abs_epub_upload.config import settings

# Set up logging
logger = logging.getLogger(__name__)


async def trigger_library_scan() -> Tuple[bool, str]:
    """
    Trigger a library scan in Audiobookshelf.
    
    Returns:
        Tuple of (success, message)
    """
    # Check if Audiobookshelf integration is configured
    if not all([settings.ABS_URL, settings.ABS_TOKEN, settings.ABS_LIBRARY_ID]):
        return False, "Audiobookshelf integration not configured"
    
    # Construct the API URL
    scan_url = f"{settings.ABS_URL.rstrip('/')}/api/libraries/{settings.ABS_LIBRARY_ID}/scan"
    
    # Add force parameter if enabled
    if settings.ABS_FORCE_RESCAN:
        scan_url += "?force=1"
    
    # Set up headers
    headers = {
        "Authorization": f"Bearer {settings.ABS_TOKEN}",
        "Content-Type": "application/json",
    }
    
    try:
        # Make the API request
        async with httpx.AsyncClient() as client:
            response = await client.post(scan_url, headers=headers, timeout=10.0)
        
        # Check for success
        if response.status_code >= 200 and response.status_code < 300:
            return True, "Library scan triggered successfully"
        else:
            error_msg = f"Failed to trigger library scan: HTTP {response.status_code}"
            try:
                error_data = response.json()
                if "error" in error_data:
                    error_msg += f" - {error_data['error']}"
            except Exception:
                pass
            
            logger.error(error_msg)
            return False, error_msg
    
    except httpx.RequestError as e:
        error_msg = f"Error connecting to Audiobookshelf: {str(e)}"
        logger.error(error_msg)
        return False, error_msg
    
    except Exception as e:
        error_msg = f"Unexpected error triggering library scan: {str(e)}"
        logger.error(error_msg)
        return False, error_msg
