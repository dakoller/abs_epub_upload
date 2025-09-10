Here’s your finalized **PRD** in clean Markdown format – ready to drop into a repo as `PRD.md`:

````markdown
# PRD: EPUB Upload & Validator Microservice

## 1. Goal

A lightweight HTTP microservice, deployed via `docker-compose`, that:

- Accepts EPUB files via `POST /upload`.
- Validates basic EPUB integrity (ZIP + `META-INF/container.xml`).
- Stores validated files into a host-mounted directory via a Docker volume.
- Optionally triggers an Audiobookshelf library rescan via its API.
- Supports secure Bearer token authentication.

---

## 2. Users

- **Admin / Power User** – remote, secure upload of EPUBs to the server.
- **Automation Systems** – CI/CD pipelines, scripts, or n8n workflows that push files automatically.

---

## 3. Functional Requirements

| Feature                   | Description |
|--------------------------|-------------|
| **HTTP Endpoint**        | `POST /upload` accepting `multipart/form-data` with field `file`. |
| **Authentication**       | If `API_TOKEN` environment variable is set and not empty, require `Authorization: Bearer <token>`. Otherwise, uploads are unauthenticated. Unauthorized calls return `401 Unauthorized`. |
| **Validation**           | - Must have `.epub` extension.<br>- Enforce maximum file size if `MAX_FILE_SIZE` is set (supports `B`, `KB`, `MB`, `GB`).<br>- Check that file is a valid ZIP and contains `META-INF/container.xml`. |
| **File Handling**        | - Streamed to a temporary `.incoming/` directory under `UPLOAD_DIR`.<br>- Validated, then atomically renamed into `UPLOAD_DIR`.<br>- Sanitizes file names, adds numeric suffix on collisions. |
| **Audiobookshelf Rescan**| If `ABS_URL`, `ABS_TOKEN`, and `ABS_LIBRARY_ID` are set, automatically `POST` to `/api/libraries/<ID>/scan`. Adds `?force=1` if `ABS_FORCE_RESCAN=1`. Network errors or 4xx/5xx responses do not block the upload. |
| **Responses**            | - `200` with JSON `{status, filename, bytes, path, abs_rescan}` on success.<br>- `400` for invalid or too-large files.<br>- `401` for unauthorized requests (if auth enforced).<br>- `500` on internal errors. |
| **Health Endpoint**      | `GET /health` → `{ "status": "ok" }`. Used for Docker healthcheck. |

---

## 4. Non-Functional & Security Requirements

- **Image Hardening**
  - Minimal base image (`python:3.12-slim`).
  - Runs as **non-root** user with configurable UID/GID (`PUID`, `PGID`).
  - Root filesystem read-only (`read_only: true`), only `/ebooks` (volume) and `/tmp` (tmpfs) writable.
  - Drop all Linux capabilities (`cap_drop: ALL`).
  - `no-new-privileges` security option set.
- **Resilience**
  - Streamed uploads (no memory blowups on large files).
  - Atomic file writes (validated files never partially written).
  - Upload success is independent of Audiobookshelf availability.
- **Observability**
  - Healthcheck endpoint for container orchestrators.
  - Upload responses include rescan status for troubleshooting.
- **Portability**
  - Deployable via a single `docker-compose.yml`.
  - Configurable via environment variables only (12-factor style).
- **Stateless**
  - No database; persists only to mounted directory.

---

## 5. Configuration

| Variable          | Default       | Purpose |
|------------------|-------------|---------|
| `UPLOAD_DIR`     | `/ebooks`   | Target directory for validated EPUBs. |
| `MAX_FILE_SIZE`  | *(unset)*   | Max file size (e.g., `50MB`). |
| `API_TOKEN`      | *(unset)*   | Bearer token; if empty, no auth is enforced. |
| `ABS_URL`        | *(unset)*   | Audiobookshelf base URL, e.g. `http://abs.local:13378`. |
| `ABS_TOKEN`      | *(unset)*   | ABS API Bearer token. |
| `ABS_LIBRARY_ID` | *(unset)*   | Target Audiobookshelf library ID. |
| `ABS_FORCE_RESCAN`| `0`        | If `1`, forces full rescan. |
| `PUID` / `PGID`  | `1000`      | UID/GID of container user (matches host permissions). |

---

## 6. Deployment Example

### `docker-compose.yml`
```yaml
version: "3.9"

services:
  epub-uploader:
    build:
      context: .
      dockerfile: Dockerfile
      args:
        PUID: ${PUID:-1000}
        PGID: ${PGID:-1000}
    ports:
      - "8080:8080"
    environment:
      UPLOAD_DIR: /ebooks
      MAX_FILE_SIZE: 50MB
      API_TOKEN: ${API_TOKEN:-}
      ABS_URL: ${ABS_URL:-}
      ABS_TOKEN: ${ABS_TOKEN:-}
      ABS_LIBRARY_ID: ${ABS_LIBRARY_ID:-}
      ABS_FORCE_RESCAN: ${ABS_FORCE_RESCAN:-0}
    volumes:
      - ./ebooks:/ebooks:rw
    read_only: true
    tmpfs:
      - /tmp:rw,noexec,nosuid,nodev,size=64m
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health').read()"]
      interval: 30s
      timeout: 3s
      retries: 3
      start_period: 10s
    user: "${PUID:-1000}:${PGID:-1000}"
````

---

## 7. Success Metrics

* **100% valid EPUBs** accepted and placed in library directory without corruption.
* **100% invalid uploads** rejected with clear error messages.
* If ABS config is set, **>95% rescan triggers succeed** (logged status available in response).
* Container stays <50MB memory during typical uploads.

---

## 8. Out of Scope

* Deep EPUB semantic validation (links, spine, NCX).
* Authentication/authorization beyond single Bearer token.
* Web UI — this is API-only.
* Automatic retries for Audiobookshelf scans (future enhancement possible).

