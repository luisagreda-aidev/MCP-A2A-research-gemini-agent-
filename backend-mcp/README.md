# 🔍 Research Agent MCP Server

Un servidor MCP (Model Context Protocol) especializado en investigación web avanzada que expone un agente de investigación completo usando FastMCP.

## 🎯 Características

- **🤖 Agente Completo**: Expone todo el flujo de investigación como una herramienta MCP
- **🔍 Investigación Avanzada**: Búsqueda web iterativa con Google Search API
- **🧠 IA Inteligente**: Usa modelos Gemini para análisis y síntesis
- **📚 Citas Verificadas**: Incluye fuentes y referencias en todas las respuestas
- **⚡ Múltiples Modos**: Investigación rápida, estándar y profunda
- **🐳 Docker Ready**: Deployment fácil con Docker y Docker Compose
- **📊 Monitoreo**: Logging detallado y métricas opcionales

## 🚀 Inicio Rápido

### Prerrequisitos

- Python 3.11+
- [UV](https://docs.astral.sh/uv/) (gestor de paquetes)
- Docker (opcional)
- API Key de Google Gemini

### Instalación

1. **Clonar el repositorio**:
```bash
git clone <repository-url>
cd backend-mcp
```

2. **Configurar variables de entorno**:
```bash
cp .env.example .env
# Editar .env con tu GEMINI_API_KEY
```

3. **Instalar dependencias**:
```bash
uv sync
```

4. **Ejecutar el servidor**:
```bash
# Modo STDIO (para Claude Desktop, etc.)
uv run src/mcp_server.py

# Modo HTTP (para clientes web)
MCP_TRANSPORT=http MCP_PORT=8000 uv run src/mcp_server.py
```

## 🐳 Deployment con Docker

### Docker Compose (Recomendado)

```bash
# Configurar variables de entorno
cp .env.example .env
# Editar .env con tu configuración

# Iniciar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f research-agent-http
```

### Docker Manual

```bash
# Build
docker build -t research-agent-mcp .

# Ejecutar con STDIO
docker run -it --rm \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  research-agent-mcp

# Ejecutar con HTTP
docker run -d \
  -p 8000:8000 \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  -e MCP_TRANSPORT=http \
  --name research-agent \
  research-agent-mcp
```

## 🔧 Configuración

### Variables de Entorno

| Variable | Descripción | Valor por Defecto |
|----------|-------------|-------------------|
| `GEMINI_API_KEY` | API Key de Google Gemini (requerido) | - |
| `MCP_TRANSPORT` | Transporte MCP (stdio/http) | `stdio` |
| `MCP_HOST` | Host para HTTP | `0.0.0.0` |
| `MCP_PORT` | Puerto para HTTP | `8000` |
| `LOG_LEVEL` | Nivel de logging | `INFO` |
| `NUMBER_OF_INITIAL_QUERIES` | Consultas iniciales | `3` |
| `MAX_RESEARCH_LOOPS` | Loops máximos | `2` |

### Modelos Soportados

- **gemini-2.0-flash**: Rápido, para generación de consultas
- **gemini-2.5-flash**: Balanceado, para análisis
- **gemini-2.5-pro**: Avanzado, para síntesis final

## 🛠️ Herramientas MCP

### `research_agent`

Herramienta principal que ejecuta investigación completa.

```json
{
  "tool": "research_agent",
  "parameters": {
    "query": "Latest developments in artificial intelligence",
    "max_research_loops": 2,
    "initial_queries": 3,
    "model": "gemini-2.5-pro"
  }
}
```

### `quick_research`

Investigación rápida optimizada para velocidad.

```json
{
  "tool": "quick_research",
  "parameters": {
    "query": "What is quantum computing?"
  }
}
```

### `deep_research`

Investigación profunda optimizada para calidad.

```json
{
  "tool": "deep_research",
  "parameters": {
    "query": "Impact of climate change on global economy"
  }
}
```

## 📚 Recursos MCP

- `agent://capabilities`: Capacidades del agente
- `agent://examples`: Ejemplos de uso
- `config://system`: Configuración del sistema

## 🎨 Prompts MCP

- `research_prompt`: Genera prompts optimizados para investigación
- `comparative_research_prompt`: Prompts para investigación comparativa
- `technical_research_prompt`: Prompts para investigación técnica

## 🔌 Configuración de Clientes

### Claude Desktop

```json
{
  "mcpServers": {
    "research-agent": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "GEMINI_API_KEY=your_api_key_here",
        "research-agent-mcp:latest"
      ]
    }
  }
}
```

### Cliente Python

```python
import asyncio
from fastmcp import Client

async def main():
    config = {
        "mcpServers": {
            "research": {
                "url": "http://localhost:8000/mcp"
            }
        }
    }
    
    async with Client(config) as client:
        result = await client.call_tool("research_agent", {
            "query": "Latest AI developments 2024"
        })
        print(result)

asyncio.run(main())
```

## 🧪 Testing

```bash
# Ejecutar todos los tests
./scripts/test.sh

# Tests específicos
uv run pytest tests/ -v
uv run pytest tests/test_mcp_server.py -v

# Linting y formateo
uv run ruff check src/
uv run black src/
```

## 📊 Monitoreo

### Logs

```bash
# Docker Compose
docker-compose logs -f research-agent-http

# Docker manual
docker logs -f research-agent

# Local
tail -f logs/mcp-server.log
```

### Health Check

```bash
# HTTP mode
curl http://localhost:8000/health

# Docker
docker exec research-agent-http python -c "print('Server is running')"
```

## 🔧 Desarrollo

### Estructura del Proyecto

```
backend-mcp/
├── src/
│   ├── mcp_server.py          # Servidor MCP principal
│   ├── research/              # Lógica de investigación (clonada del original)
│   │   ├── graph.py           # Grafo de LangGraph
│   │   ├── configuration.py   # Configuración
│   │   ├── prompts.py         # Prompts del sistema
│   │   ├── state.py           # Estados del grafo
│   │   ├── tools_and_schemas.py # Esquemas
│   │   └── utils.py           # Utilidades
│   └── utils/                 # Utilidades MCP
├── tests/                     # Tests
├── scripts/                   # Scripts de deployment
├── docs/                      # Documentación
└── logs/                      # Logs del servidor
```

### Modo Desarrollo

```bash
# Servidor con hot-reload
docker-compose up research-agent-dev

# O localmente
uv run --reload src/mcp_server.py
```

## 📈 Performance

| Modo | Tiempo Estimado | Consultas | Loops | Modelo |
|------|----------------|-----------|-------|--------|
| Quick | 30-60s | 2 | 1 | gemini-2.0-flash |
| Standard | 60-120s | 3 | 2 | gemini-2.5-pro |
| Deep | 120-300s | 5 | 3 | gemini-2.5-pro |

## 🤝 Contribuir

1. Fork el repositorio
2. Crear una rama feature (`git checkout -b feature/amazing-feature`)
3. Commit los cambios (`git commit -m 'Add amazing feature'`)
4. Push a la rama (`git push origin feature/amazing-feature`)
5. Abrir un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo [LICENSE](LICENSE) para más detalles.

## 🆘 Soporte

- **Issues**: [GitHub Issues](https://github.com/research-agent/mcp-server/issues)
- **Documentación**: [Docs](./docs/)
- **Ejemplos**: [Examples](./examples/)

## 🙏 Agradecimientos

- [FastMCP](https://github.com/jlowin/fastmcp) - Framework MCP para Python
- [LangGraph](https://github.com/langchain-ai/langgraph) - Framework de grafos para LLMs
- [Google Gemini](https://ai.google.dev/) - Modelos de IA utilizados