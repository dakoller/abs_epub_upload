# Project Roadmap: EPUB Upload & Validator Microservice

## Project Goals

- Create a lightweight HTTP microservice for EPUB file uploads
- Validate EPUB integrity before storing
- Store validated files in a host-mounted directory
- Optionally trigger Audiobookshelf library rescans
- Implement secure Bearer token authentication
- Deploy via Docker Compose

## Key Features

- [x] Project setup and documentation
- [ ] HTTP endpoint for file uploads (`POST /upload`)
- [ ] EPUB validation (ZIP + META-INF/container.xml)
- [ ] File handling (streaming, validation, storage)
- [ ] Authentication via Bearer token
- [ ] Audiobookshelf integration for library rescans
- [ ] Health endpoint (`GET /health`)
- [ ] Docker containerization with security hardening
- [ ] Configuration via environment variables

## Completion Criteria

- 100% valid EPUBs accepted and stored without corruption
- 100% invalid uploads rejected with clear error messages
- >95% Audiobookshelf rescan triggers succeed when configured
- Container memory usage stays below 50MB during typical uploads
- All security requirements implemented (non-root user, read-only filesystem, etc.)
- Deployable via a single docker-compose.yml file

## Progress Tracker

### Completed Tasks

- [x] Initial project documentation created

### In Progress

- [ ] Project setup and environment configuration

### Upcoming

- [ ] Implement HTTP server with upload endpoint
- [ ] Implement EPUB validation
- [ ] Implement file handling and storage
- [ ] Implement authentication
- [ ] Implement Audiobookshelf integration
- [ ] Implement health endpoint
- [ ] Create Dockerfile and docker-compose.yml
- [ ] Test and validate all requirements

## Future Considerations

- Deep EPUB semantic validation (links, spine, NCX)
- Enhanced authentication/authorization beyond single Bearer token
- Web UI for manual uploads
- Automatic retries for Audiobookshelf scans
