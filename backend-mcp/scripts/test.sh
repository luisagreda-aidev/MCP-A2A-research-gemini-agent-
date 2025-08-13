#!/bin/bash
# Script de testing para Research Agent MCP Server

set -e

echo "🧪 Testing Research Agent MCP Server..."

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

# Verificar que UV está instalado
if ! command -v uv &> /dev/null; then
    error "UV is not installed. Please install it first"
fi

# Configurar variables de entorno para tests
export GEMINI_API_KEY="test_key"

# Instalar dependencias
log "📦 Installing dependencies..."
uv sync

# Ejecutar linting
log "🔍 Running linting..."
uv run ruff check src/ tests/
success "Linting passed!"

# Ejecutar formateo
log "🎨 Checking code formatting..."
uv run black --check src/ tests/
success "Code formatting is correct!"

# Ejecutar type checking
log "🔍 Running type checking..."
uv run mypy src/
success "Type checking passed!"

# Ejecutar tests unitarios
log "🧪 Running unit tests..."
uv run pytest tests/ -v --cov=src --cov-report=term-missing
success "Unit tests passed!"

# Test de importación
log "📥 Testing imports..."
uv run python -c "
from src.mcp_server import mcp, research_agent, quick_research, deep_research
from src.research.graph import graph
from src.research.configuration import Configuration
print('✅ All imports successful')
"
success "Import tests passed!"

# Test de configuración
log "⚙️ Testing configuration..."
uv run python -c "
import os
os.environ['GEMINI_API_KEY'] = 'test_key'
from src.research.configuration import Configuration
config = Configuration()
print(f'✅ Configuration loaded: {config.query_generator_model}')
"
success "Configuration tests passed!"

# Test básico del servidor MCP
log "🔌 Testing MCP server instantiation..."
uv run python -c "
import os
os.environ['GEMINI_API_KEY'] = 'test_key'
from src.mcp_server import mcp
print(f'✅ MCP server instantiated')
print(f'Tools: {len(mcp._tools)}')
print(f'Resources: {len(mcp._resources)}')
print(f'Prompts: {len(mcp._prompts)}')
"
success "MCP server tests passed!"

# Test de Docker build (opcional)
if command -v docker &> /dev/null; then
    log "🐳 Testing Docker build..."
    docker build -t research-agent-mcp:test .
    success "Docker build test passed!"
    
    # Cleanup
    docker rmi research-agent-mcp:test
else
    echo "⚠️ Docker not found, skipping Docker tests"
fi

success "🎉 All tests passed!"

echo ""
echo "📊 Test Summary:"
echo "  ✅ Linting"
echo "  ✅ Code formatting"
echo "  ✅ Type checking"
echo "  ✅ Unit tests"
echo "  ✅ Import tests"
echo "  ✅ Configuration tests"
echo "  ✅ MCP server tests"
if command -v docker &> /dev/null; then
    echo "  ✅ Docker build tests"
fi