# Codebase Summary

## Key Components and Their Interactions

### Main Application
- **app.py**: Main FastAPI application entry point
- **config.py**: Configuration management using Pydantic settings
- **routes.py**: API route definitions

### Core Functionality
- **validators.py**: EPUB validation logic
- **file_handlers.py**: File processing and storage
- **auth.py**: Authentication middleware

### External Integrations
- **audiobookshelf.py**: Audiobookshelf API client for library rescans

### Deployment
- **Dockerfile**: Container definition
- **docker-compose.yml**: Service orchestration

## Data Flow

1. Client sends EPUB file to `/upload` endpoint
2. Authentication middleware validates Bearer token (if configured)
3. File is streamed to temporary directory
4. Validation checks file extension, ZIP structure, and container.xml
5. Valid files are moved to target directory with collision handling
6. Audiobookshelf rescan is triggered (if configured)
7. Response is sent to client with status information

## External Dependencies

### Python Packages
- FastAPI: Web framework
- Pydantic: Settings and validation
- aiofiles: Async file operations
- httpx: Async HTTP client
- python-multipart: For handling file uploads

### External Services
- Audiobookshelf: Optional integration for library rescans

## Recent Significant Changes

- Initial project setup and documentation

## User Feedback Integration

- No user feedback yet as the project is in initial development
