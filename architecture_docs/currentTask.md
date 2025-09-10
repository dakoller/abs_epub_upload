# Current Task

## Current Objectives

- Understand the project requirements and goals
- Set up the project structure and documentation
- Plan the implementation approach

## Context

This project aims to create a lightweight HTTP microservice for uploading and validating EPUB files. The service will:
- Accept EPUB files via a POST endpoint
- Validate the files for basic integrity
- Store valid files in a configured directory
- Optionally trigger Audiobookshelf library rescans

The service will be deployed via Docker Compose with security hardening measures.

## Next Steps

1. Set up the Python project structure
   - Create a virtual environment
   - Set up the project directory structure
   - Create initial Python files

2. Implement the HTTP server
   - Set up a lightweight HTTP server (FastAPI recommended)
   - Implement the upload endpoint
   - Implement the health endpoint

3. Implement EPUB validation
   - Check file extension
   - Validate ZIP structure
   - Check for META-INF/container.xml

4. Implement file handling
   - Stream uploads to temporary directory
   - Validate files
   - Move valid files to target directory
   - Handle filename collisions

5. Implement authentication
   - Add Bearer token authentication
   - Make it optional based on configuration

6. Implement Audiobookshelf integration
   - Add configuration for ABS connection
   - Implement API call to trigger rescans
   - Handle errors gracefully

7. Create Docker configuration
   - Create Dockerfile
   - Create docker-compose.yml
   - Implement security hardening

8. Test the implementation
   - Test with valid and invalid EPUB files
   - Test authentication
   - Test Audiobookshelf integration
   - Test Docker deployment
