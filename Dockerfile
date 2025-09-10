FROM python:3.12-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app

# Create a non-root user
ARG PUID=1000
ARG PGID=1000
RUN groupadd -g $PGID appuser && \
    useradd -u $PUID -g $PGID -s /bin/bash -m appuser

# Create necessary directories
RUN mkdir -p /app /ebooks /ebooks/.incoming && \
    chown -R appuser:appuser /app /ebooks

# Set working directory
WORKDIR /app

# Copy requirements first to leverage Docker cache
COPY pyproject.toml /app/

# Install dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir .

# Copy application code
COPY --chown=appuser:appuser . /app/

# Switch to non-root user
USER appuser

# Expose port
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health').read()"

# Run the application
CMD ["python", "main.py"]
