# 🔍 MCP A2A Research Gemini Agent

Un sistema completo de investigación web con agentes de IA que incluye tanto una aplicación web tradicional como un servidor MCP (Model Context Protocol) para integración universal con clientes de IA.

## 🎯 Descripción del Proyecto

Este repositorio contiene un sistema multi-agente de investigación web que utiliza Google Gemini para realizar investigaciones avanzadas con múltiples iteraciones, análisis de resultados y síntesis final con citas verificadas.

### 🏗️ Arquitectura del Sistema

```
📁 MCP-A2A-research-gemini-agent/
├── 🌐 frontend/           # Aplicación React para interfaz web
├── ⚙️ backend/            # API FastAPI original
├── 🤖 backend-mcp/        # Servidor MCP para integración universal
└── 📚 docs/              # Documentación del proyecto
```

## ✨ Características Principales

### 🔍 **Investigación Web Avanzada**
- **Generación inteligente** de consultas de búsqueda
- **Búsqueda iterativa** con Google Search API
- **Análisis y reflexión** sobre resultados
- **Síntesis final** con citas verificadas

### 🤖 **Doble Implementación**
1. **Aplicación Web Tradicional** (frontend + backend)
2. **Servidor MCP** para integración con Claude Desktop, LM Studio, etc.

### 🧠 **Modelos de IA Soportados**
- **Gemini 2.0 Flash** - Generación rápida de consultas
- **Gemini 2.5 Flash** - Análisis y reflexión
- **Gemini 2.5 Pro** - Síntesis final de alta calidad

## 🚀 Inicio Rápido

### Opción 1: Servidor MCP (Recomendado para IA)

```bash
# Clonar repositorio
git clone https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-.git
cd MCP-A2A-research-gemini-agent-

# Configurar servidor MCP
cd backend-mcp
cp .env.example .env
# Editar .env con tu GEMINI_API_KEY

# Deployment rápido con Docker
make setup
make build
make deploy-compose

# Verificar funcionamiento
make compose-logs
```

### Opción 2: Aplicación Web Completa

```bash
# Backend
cd backend
cp .env.example .env
# Configurar GEMINI_API_KEY
uv sync
uv run src/agent/app.py

# Frontend (en otra terminal)
cd frontend
npm install
npm run dev
```

## 🔌 Integración con Clientes MCP

### Claude Desktop

1. **Configurar servidor MCP**:
```bash
cd backend-mcp
make build
make deploy
```

2. **Configurar Claude Desktop**:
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

### Otros Clientes MCP

El servidor es compatible con cualquier cliente que soporte el protocolo MCP:
- **LM Studio**
- **Clientes Python personalizados**
- **Aplicaciones web con HTTP**

## 🛠️ Herramientas MCP Disponibles

### `research_agent`
Investigación completa con configuración personalizable:
```json
{
  "query": "Latest developments in AI",
  "max_research_loops": 2,
  "initial_queries": 3,
  "model": "gemini-2.5-pro"
}
```

### `quick_research`
Investigación rápida optimizada para velocidad:
```json
{
  "query": "What is quantum computing?"
}
```

### `deep_research`
Investigación profunda optimizada para calidad:
```json
{
  "query": "Impact of climate change on global economy"
}
```

## 📊 Comparación de Implementaciones

| Característica | Aplicación Web | Servidor MCP |
|----------------|----------------|--------------|
| **Interfaz** | React UI | Universal MCP |
| **Acceso** | Navegador web | Cualquier cliente MCP |
| **Deployment** | Frontend + Backend | Solo Backend |
| **Integración** | Standalone | Claude, LM Studio, etc. |
| **Uso** | Aplicación específica | Herramienta universal |

## 🏗️ Arquitectura Técnica

### Backend Original
- **FastAPI** para API REST
- **LangGraph** para flujo de agentes
- **Google Gemini** para IA
- **Google Search API** para búsquedas

### Servidor MCP
- **FastMCP** como framework base
- **Mismo grafo LangGraph** reutilizado
- **Protocolo MCP** estándar
- **Docker** para deployment

### Frontend
- **React** con TypeScript
- **Tailwind CSS** para estilos
- **Componentes UI** modernos

## 📚 Documentación

- **[README Backend](backend/README.md)** - API FastAPI original
- **[README MCP](backend-mcp/README.md)** - Servidor MCP completo
- **[Guía de Deployment](backend-mcp/DEPLOYMENT_GUIDE.md)** - Deployment paso a paso
- **[Ejemplos de Uso](backend-mcp/examples/)** - Clientes y configuraciones

## 🧪 Testing

```bash
# Tests del servidor MCP
cd backend-mcp
make test

# Tests del backend original
cd backend
uv run pytest

# Validación completa
cd backend-mcp
./scripts/test.sh
```

## 🚀 Deployment en Producción

### Docker Compose (Recomendado)
```bash
cd backend-mcp
docker-compose up -d
```

### Kubernetes
```bash
# Próximamente: manifiestos K8s
```

### Cloud Providers
- **AWS**: ECS/EKS ready
- **Google Cloud**: Cloud Run compatible
- **Azure**: Container Instances ready

## 🤝 Contribuir

1. Fork el repositorio
2. Crear rama feature (`git checkout -b feature/amazing-feature`)
3. Commit cambios (`git commit -m 'Add amazing feature'`)
4. Push a la rama (`git push origin feature/amazing-feature`)
5. Abrir Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver [LICENSE](LICENSE) para más detalles.

## 🆘 Soporte

- **Issues**: [GitHub Issues](https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-/issues)
- **Documentación**: Ver carpetas individuales
- **Ejemplos**: [backend-mcp/examples/](backend-mcp/examples/)

## 🙏 Agradecimientos

- [FastMCP](https://github.com/jlowin/fastmcp) - Framework MCP
- [LangGraph](https://github.com/langchain-ai/langgraph) - Framework de agentes
- [Google Gemini](https://ai.google.dev/) - Modelos de IA
- [Model Context Protocol](https://modelcontextprotocol.io/) - Protocolo estándar

---

**⭐ Si este proyecto te resulta útil, ¡dale una estrella en GitHub!**