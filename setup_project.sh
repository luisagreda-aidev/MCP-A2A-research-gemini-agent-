#!/bin/bash

# Script de setup completo para MCP A2A Research Gemini Agent
# Este script configura todo el proyecto desde cero

set -e

echo "🔍 MCP A2A Research Gemini Agent - Setup Script"
echo "=============================================="

# Colores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log() {
    echo -e "${BLUE}[$(date +'%H:%M:%S')]${NC} $1"
}

success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

error() {
    echo -e "${RED}[ERROR]${NC} $1"
    exit 1
}

# Verificar prerrequisitos
log "Checking prerequisites..."

# Verificar Git
if ! command -v git &> /dev/null; then
    error "Git is not installed. Please install Git first."
fi

# Verificar Python
if ! command -v python &> /dev/null && ! command -v python3 &> /dev/null; then
    error "Python is not installed. Please install Python 3.11+ first."
fi

# Verificar Node.js (para frontend)
if ! command -v node &> /dev/null; then
    warning "Node.js is not installed. Frontend setup will be skipped."
    SKIP_FRONTEND=true
fi

# Verificar Docker (opcional)
if ! command -v docker &> /dev/null; then
    warning "Docker is not installed. Docker deployment will be skipped."
    SKIP_DOCKER=true
fi

success "Prerequisites check completed!"

# Setup Backend Original
log "Setting up original backend..."
cd backend
if [ ! -f ".env" ]; then
    cp .env.example .env
    warning "Created .env file. Please edit it with your GEMINI_API_KEY"
fi

# Verificar UV
if command -v uv &> /dev/null; then
    log "Installing backend dependencies with UV..."
    uv sync
else
    warning "UV not found. Please install UV for faster dependency management."
    if command -v pip &> /dev/null; then
        log "Installing dependencies with pip..."
        pip install -e .
    fi
fi

cd ..
success "Backend setup completed!"

# Setup MCP Backend
log "Setting up MCP backend..."
cd backend-mcp
if [ ! -f ".env" ]; then
    cp .env.example .env
    warning "Created .env file. Please edit it with your GEMINI_API_KEY"
fi

# Hacer scripts ejecutables
chmod +x scripts/*.sh

if command -v uv &> /dev/null; then
    log "Installing MCP backend dependencies..."
    uv sync
fi

# Setup directorios
mkdir -p logs data

cd ..
success "MCP backend setup completed!"

# Setup Frontend
if [ "$SKIP_FRONTEND" != true ]; then
    log "Setting up frontend..."
    cd frontend
    
    if command -v npm &> /dev/null; then
        log "Installing frontend dependencies..."
        npm install
    elif command -v yarn &> /dev/null; then
        log "Installing frontend dependencies with Yarn..."
        yarn install
    fi
    
    cd ..
    success "Frontend setup completed!"
fi

# Docker setup
if [ "$SKIP_DOCKER" != true ]; then
    log "Setting up Docker..."
    cd backend-mcp
    
    log "Building Docker image..."
    docker build -t research-agent-mcp:latest .
    
    cd ..
    success "Docker setup completed!"
fi

# Crear archivo de configuración local
log "Creating local configuration..."
cat > local_config.md << EOF
# Local Configuration

## Environment Setup

### Backend Original
\`\`\`bash
cd backend
# Edit .env with your GEMINI_API_KEY
uv run src/agent/app.py
\`\`\`

### MCP Backend
\`\`\`bash
cd backend-mcp
# Edit .env with your GEMINI_API_KEY
make run-http  # For HTTP mode
# OR
make run       # For STDIO mode
\`\`\`

### Frontend
\`\`\`bash
cd frontend
npm run dev
\`\`\`

## Quick Start Commands

### MCP Server (Recommended)
\`\`\`bash
cd backend-mcp
make setup
make build
make deploy-compose
\`\`\`

### Full Stack Application
\`\`\`bash
# Terminal 1 - Backend
cd backend
uv run src/agent/app.py

# Terminal 2 - Frontend
cd frontend
npm run dev
\`\`\`

## Testing

### MCP Server
\`\`\`bash
cd backend-mcp
make test
\`\`\`

### Example Client
\`\`\`bash
cd backend-mcp
make example
\`\`\`

## Configuration Files Created

- \`backend/.env\` - Backend configuration
- \`backend-mcp/.env\` - MCP server configuration
- \`backend-mcp/logs/\` - Log directory
- \`backend-mcp/data/\` - Data directory

## Next Steps

1. Edit .env files with your GEMINI_API_KEY
2. Choose your deployment method:
   - MCP Server: \`cd backend-mcp && make deploy-compose\`
   - Full Stack: Run backend and frontend separately
3. Test the setup with provided examples
4. Configure Claude Desktop or other MCP clients

EOF

success "Setup completed successfully!"

echo ""
echo "📋 Setup Summary:"
echo "=================="
echo "✅ Git repository initialized"
echo "✅ Backend configured"
echo "✅ MCP backend configured"
if [ "$SKIP_FRONTEND" != true ]; then
    echo "✅ Frontend configured"
else
    echo "⚠️ Frontend skipped (Node.js not found)"
fi
if [ "$SKIP_DOCKER" != true ]; then
    echo "✅ Docker image built"
else
    echo "⚠️ Docker setup skipped (Docker not found)"
fi
echo "✅ Local configuration created"

echo ""
echo "🚀 Quick Start:"
echo "==============="
echo "1. Edit .env files with your GEMINI_API_KEY:"
echo "   - backend/.env"
echo "   - backend-mcp/.env"
echo ""
echo "2. Start MCP server:"
echo "   cd backend-mcp && make deploy-compose"
echo ""
echo "3. Or start full stack:"
echo "   Terminal 1: cd backend && uv run src/agent/app.py"
echo "   Terminal 2: cd frontend && npm run dev"
echo ""
echo "📚 See local_config.md for detailed instructions"
echo ""
echo "🎉 Your MCP A2A Research Gemini Agent is ready!"