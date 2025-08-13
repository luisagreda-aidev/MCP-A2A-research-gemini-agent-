#!/bin/bash
# Script de deployment para Research Agent MCP Server

set -e

echo "🚀 Deploying Research Agent MCP Server..."

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Función para logging
log() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
    exit 1
}

success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

# Verificar que UV está instalado
if ! command -v uv &> /dev/null; then
    error "UV is not installed. Please install it first: curl -LsSf https://astral.sh/uv/install.sh | sh"
fi

# Verificar variables de entorno
if [ -z "$GEMINI_API_KEY" ]; then
    error "GEMINI_API_KEY environment variable is required"
fi

# Verificar que estamos en el directorio correcto
if [ ! -f "pyproject.toml" ]; then
    error "pyproject.toml not found. Please run this script from the project root."
fi

# Instalar dependencias
log "📦 Installing dependencies..."
uv sync

# Ejecutar tests
log "🧪 Running tests..."
if ! uv run pytest tests/ -v; then
    error "Tests failed. Deployment aborted."
fi
success "Tests passed!"

# Build Docker image
log "🐳 Building Docker image..."
docker build -t research-agent-mcp:latest .
success "Docker image built successfully!"

# Deployment según el modo
MODE=${1:-stdio}

case $MODE in
    "stdio")
        log "📡 Deploying with STDIO transport..."
        docker run -it --rm \
            -e GEMINI_API_KEY=$GEMINI_API_KEY \
            -e MCP_TRANSPORT=stdio \
            -e LOG_LEVEL=${LOG_LEVEL:-INFO} \
            --name research-agent-stdio \
            research-agent-mcp:latest
        ;;
    "http")
        log "🌐 Deploying with HTTP transport..."
        PORT=${MCP_PORT:-8000}
        docker run -d \
            -p $PORT:8000 \
            -e GEMINI_API_KEY=$GEMINI_API_KEY \
            -e MCP_TRANSPORT=http \
            -e MCP_HOST=0.0.0.0 \
            -e MCP_PORT=8000 \
            -e LOG_LEVEL=${LOG_LEVEL:-INFO} \
            --name research-agent-http \
            research-agent-mcp:latest
        success "Server running at http://localhost:$PORT"
        ;;
    "compose")
        log "🐙 Deploying with Docker Compose..."
        if [ ! -f ".env" ]; then
            warning ".env file not found. Creating from .env.example..."
            cp .env.example .env
            warning "Please edit .env file with your configuration before running again."
            exit 1
        fi
        docker-compose up -d
        success "Services started with Docker Compose"
        ;;
    "dev")
        log "🔧 Starting development server..."
        uv run src/mcp_server.py
        ;;
    *)
        error "Invalid mode. Use: stdio, http, compose, or dev"
        ;;
esac

success "🎉 Deployment completed!"

# Mostrar información útil
echo ""
echo "📋 Useful commands:"
echo "  - View logs: docker logs research-agent-http"
echo "  - Stop server: docker stop research-agent-http"
echo "  - Remove container: docker rm research-agent-http"
echo "  - View compose logs: docker-compose logs -f"
echo "  - Stop compose: docker-compose down"