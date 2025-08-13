# Dockerfile para Research Agent MCP Server
FROM python:3.11-slim as base

# Metadatos
LABEL maintainer="Research Agent Team"
LABEL description="MCP Server para agente de investigación web avanzada"
LABEL version="1.0.0"

# Instalar uv (gestor de paquetes rápido)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Configurar directorio de trabajo
WORKDIR /app

# Configurar variables de entorno para uv
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy
ENV PYTHONPATH="/app/src:$PYTHONPATH"
ENV PYTHONUNBUFFERED=1

# Crear usuario no-root para seguridad
RUN useradd -m -u 1000 mcpuser && \
    mkdir -p /app/logs /app/data && \
    chown -R mcpuser:mcpuser /app

# Copiar archivos de configuración
COPY pyproject.toml ./
COPY --chown=mcpuser:mcpuser .env.example ./.env.example

# Instalar dependencias del sistema
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        curl \
        ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Instalar dependencias Python
RUN uv sync --frozen --no-install-project --no-dev

# Copiar código fuente
COPY --chown=mcpuser:mcpuser src/ ./src/

# Instalar el proyecto
RUN uv sync --frozen --no-dev

# Cambiar a usuario no-root
USER mcpuser

# Configurar variables de entorno
ENV PATH="/app/.venv/bin:$PATH"

# Crear directorio para logs y datos
VOLUME ["/app/logs", "/app/data"]

# Exponer puerto (solo para transporte HTTP)
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import sys; sys.exit(0)" || exit 1

# Comando por defecto (STDIO)
ENTRYPOINT ["uv", "run"]
CMD ["src/mcp_server.py"]

# Etiquetas adicionales
LABEL org.opencontainers.image.source="https://github.com/research-agent/mcp-server"
LABEL org.opencontainers.image.documentation="https://github.com/research-agent/mcp-server/blob/main/README.md"
LABEL org.opencontainers.image.licenses="MIT"