.PHONY: all install test lint format build run run-http run-dev clean help

# Variables
DOCKER_IMAGE = research-agent-mcp
DOCKER_TAG = latest
PORT = 8000

# Default target
all: help

# Install dependencies
install:
	@echo "📦 Installing dependencies..."
	uv sync

# Run tests
test:
	@echo "🧪 Running tests..."
	./scripts/test.sh

# Run linting
lint:
	@echo "🔍 Running linting..."
	uv run ruff check src/ tests/
	uv run mypy src/

# Format code
format:
	@echo "🎨 Formatting code..."
	uv run black src/ tests/
	uv run isort src/ tests/
	uv run ruff check --fix src/ tests/

# Build Docker image
build:
	@echo "🐳 Building Docker image..."
	docker build -t $(DOCKER_IMAGE):$(DOCKER_TAG) .

# Run with STDIO (default)
run:
	@echo "📡 Running MCP server with STDIO..."
	uv run src/mcp_server.py

# Run with HTTP
run-http:
	@echo "🌐 Running MCP server with HTTP on port $(PORT)..."
	MCP_TRANSPORT=http MCP_PORT=$(PORT) uv run src/mcp_server.py

# Run development server
run-dev:
	@echo "🔧 Running development server..."
	docker-compose up research-agent-dev

# Run with Docker Compose
compose-up:
	@echo "🐙 Starting services with Docker Compose..."
	docker-compose up -d

# Stop Docker Compose services
compose-down:
	@echo "🛑 Stopping Docker Compose services..."
	docker-compose down

# View Docker Compose logs
compose-logs:
	@echo "📋 Viewing Docker Compose logs..."
	docker-compose logs -f

# Deploy with script
deploy:
	@echo "🚀 Deploying with script..."
	./scripts/deploy.sh

# Deploy HTTP mode
deploy-http:
	@echo "🚀 Deploying HTTP mode..."
	./scripts/deploy.sh http

# Deploy with Docker Compose
deploy-compose:
	@echo "🚀 Deploying with Docker Compose..."
	./scripts/deploy.sh compose

# Clean up
clean:
	@echo "🧹 Cleaning up..."
	docker-compose down --remove-orphans
	docker system prune -f
	rm -rf logs/*.log
	rm -rf .pytest_cache
	rm -rf __pycache__
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Setup environment
setup:
	@echo "⚙️ Setting up environment..."
	@if [ ! -f .env ]; then \
		cp .env.example .env; \
		echo "📝 Created .env file from .env.example"; \
		echo "⚠️ Please edit .env with your configuration"; \
	fi
	@mkdir -p logs data
	@chmod +x scripts/*.sh

# Validate configuration
validate:
	@echo "✅ Validating configuration..."
	@if [ -z "$$GEMINI_API_KEY" ]; then \
		echo "❌ GEMINI_API_KEY is not set"; \
		exit 1; \
	fi
	@echo "✅ Configuration is valid"

# Run example client
example:
	@echo "🎮 Running example client..."
	uv run examples/client_example.py

# Show logs
logs:
	@echo "📋 Showing logs..."
	@if [ -f logs/mcp-server.log ]; then \
		tail -f logs/mcp-server.log; \
	else \
		echo "No log file found"; \
	fi

# Health check
health:
	@echo "🏥 Checking server health..."
	@curl -f http://localhost:$(PORT)/health || echo "Server not responding"

# Show Docker stats
stats:
	@echo "📊 Docker container stats..."
	docker stats research-agent-http --no-stream

# Backup data
backup:
	@echo "💾 Backing up data..."
	@mkdir -p backups
	@tar -czf backups/backup-$(shell date +%Y%m%d-%H%M%S).tar.gz logs/ data/
	@echo "✅ Backup created in backups/"

# Restore data
restore:
	@echo "📥 Restoring data..."
	@if [ -z "$(FILE)" ]; then \
		echo "❌ Please specify backup file: make restore FILE=backup.tar.gz"; \
		exit 1; \
	fi
	@tar -xzf $(FILE)
	@echo "✅ Data restored from $(FILE)"

# Show help
help:
	@echo "🔍 Research Agent MCP Server - Available Commands"
	@echo "=================================================="
	@echo ""
	@echo "📦 Setup & Installation:"
	@echo "  make install      - Install dependencies with UV"
	@echo "  make setup        - Setup environment (.env, directories)"
	@echo "  make validate     - Validate configuration"
	@echo ""
	@echo "🧪 Development:"
	@echo "  make test         - Run all tests"
	@echo "  make lint         - Run linting"
	@echo "  make format       - Format code"
	@echo "  make example      - Run example client"
	@echo ""
	@echo "🐳 Docker:"
	@echo "  make build        - Build Docker image"
	@echo "  make compose-up   - Start with Docker Compose"
	@echo "  make compose-down - Stop Docker Compose"
	@echo "  make compose-logs - View Docker Compose logs"
	@echo ""
	@echo "🚀 Running:"
	@echo "  make run          - Run with STDIO transport"
	@echo "  make run-http     - Run with HTTP transport"
	@echo "  make run-dev      - Run development server"
	@echo ""
	@echo "🚀 Deployment:"
	@echo "  make deploy       - Deploy with script (STDIO)"
	@echo "  make deploy-http  - Deploy with HTTP"
	@echo "  make deploy-compose - Deploy with Docker Compose"
	@echo ""
	@echo "🔧 Utilities:"
	@echo "  make logs         - Show server logs"
	@echo "  make health       - Check server health"
	@echo "  make stats        - Show Docker stats"
	@echo "  make backup       - Backup data"
	@echo "  make restore FILE=<file> - Restore data"
	@echo "  make clean        - Clean up containers and files"
	@echo ""
	@echo "📋 Examples:"
	@echo "  make install && make setup"
	@echo "  make build && make deploy-http"
	@echo "  make compose-up && make compose-logs"