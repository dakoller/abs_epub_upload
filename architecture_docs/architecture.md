# Architecture

## Technology Choices

### Backend Framework
- **FastAPI**: Chosen for its high performance, automatic OpenAPI documentation, and simplicity for creating HTTP endpoints
- **Pydantic**: For data validation and settings management
- **Python 3.12**: For modern language features and performance improvements

### File Handling
- **aiofiles**: For asynchronous file operations
- **zipfile**: For EPUB validation (checking ZIP structure)
- **shutil**: For atomic file operations

### HTTP Client
- **httpx**: For asynchronous HTTP requests to Audiobookshelf API

### Containerization
- **Docker**: For containerization and deployment
- **Docker Compose**: For orchestration and configuration

## Architecture Decisions

### Microservice Design
- Single-purpose microservice focused on EPUB upload and validation
- Stateless design with configuration via environment variables
- No database dependency, files stored directly in mounted volume

### Security Considerations
- Non-root user execution in container
- Read-only root filesystem
- Minimal container with only required dependencies
- Dropped Linux capabilities
- No new privileges security option
- Bearer token authentication for API access

### File Processing Flow
1. File uploaded to temporary directory
2. Validation performed on temporary file
3. Valid files moved atomically to target directory
4. Filename collisions handled with numeric suffixes

### Error Handling
- Clear error responses with appropriate HTTP status codes
- Graceful handling of Audiobookshelf API failures
- Logging of all operations for troubleshooting

## Technical Debt Items

- No automatic retries for Audiobookshelf rescans
- Limited EPUB validation (only checks ZIP structure and container.xml)
- Single authentication method (Bearer token)
- No rate limiting
- No metrics collection
