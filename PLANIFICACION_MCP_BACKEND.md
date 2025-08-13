# 🚀 PLANIFICACIÓN: EXPOSICIÓN DEL BACKEND COMO SERVIDOR MCP

## 📋 TABLA DE CONTENIDOS

1. [Visión General del Proyecto](#1-visión-general-del-proyecto)
2. [¿Qué es FastMCP y Model Context Protocol?](#2-qué-es-fastmcp-y-model-context-protocol)
3. [Análisis del Sistema Actual](#3-análisis-del-sistema-actual)
4. [Arquitectura Objetivo](#4-arquitectura-objetivo)
5. [Implementación Detallada](#5-implementación-detallada)
6. [Configuración Docker](#6-configuración-docker)
7. [Deployment con UV](#7-deployment-con-uv)
8. [Testing y Validación](#8-testing-y-validación)
9. [Configuración de Clientes MCP](#9-configuración-de-clientes-mcp)
10. [Monitoreo y Mantenimiento](#10-monitoreo-y-mantenimiento)

---

## 1. VISIÓN GENERAL DEL PROYECTO

### 🎯 OBJETIVO PRINCIPAL
Crear un **backend separado** que clone exactamente la funcionalidad de tu sistema actual de investigación, pero exponiéndolo como un **servidor MCP (Model Context Protocol)** usando **FastMCP**, permitiendo que cualquier cliente compatible con MCP pueda acceder a las capacidades de investigación de tu sistema.

### 📊 COMPARACIÓN: SISTEMA ACTUAL vs MCP SERVER

| Aspecto | Sistema Actual | Servidor MCP |
|---------|---------------|--------------|
| **Interfaz** | React Frontend + FastAPI | FastMCP Server (sin frontend) |
| **Acceso** | Solo a través del frontend web | Cualquier cliente MCP |
| **Protocolo** | HTTP REST API | Model Context Protocol |
| **Deployment** | Frontend + Backend | Solo Backend MCP |
| **Uso** | Aplicación web específica | Herramienta universal para LLMs |

### 🔄 FLUJO DE TRABAJO OBJETIVO

```mermaid
graph TB
    subgraph "Cliente MCP"
        C1[Claude Desktop]
        C2[LM Studio]
        C3[Custom Client]
    end
    
    subgraph "Servidor MCP (Docker/UV)"
        MCP[FastMCP Server]
        TOOLS[Research Tools]
        RES[Resources]
        PROM[Prompts]
    end
    
    subgraph "Servicios Externos"
        GEMINI[Google Gemini API]
        SEARCH[Google Search API]
    end
    
    C1 --> MCP
    C2 --> MCP
    C3 --> MCP
    
    MCP --> TOOLS
    MCP --> RES
    MCP --> PROM
    
    TOOLS --> GEMINI
    TOOLS --> SEARCH
```

---

## 2. ¿QUÉ ES FASTMCP Y MODEL CONTEXT PROTOCOL?

### 🔌 MODEL CONTEXT PROTOCOL (MCP)
MCP es un **protocolo estándar** que permite a los LLMs conectarse de forma segura con herramientas externas, bases de datos y servicios. Es como **"el puerto USB-C para IA"**.

**Componentes principales:**
- **Tools**: Funciones que el LLM puede ejecutar (como POST endpoints)
- **Resources**: Datos que el LLM puede leer (como GET endpoints)
- **Prompts**: Plantillas reutilizables para interacciones

### 🚀 FASTMCP
FastMCP es el **framework más popular** para construir servidores y clientes MCP en Python. Características:

- **Pythonic**: Decoradores simples (`@mcp.tool`, `@mcp.resource`)
- **Múltiples transportes**: STDIO, HTTP, SSE
- **Deployment fácil**: Compatible con Docker y UV
- **Producción ready**: Autenticación, logging, métricas

### 📈 VENTAJAS DE USAR MCP

1. **Universalidad**: Tu sistema funcionará con cualquier cliente MCP
2. **Estándar**: Protocolo abierto y bien documentado
3. **Escalabilidad**: Fácil de integrar con otros sistemas
4. **Mantenimiento**: Separación clara de responsabilidades
5. **Flexibilidad**: Múltiples formas de deployment

---

## 3. ANÁLISIS DEL SISTEMA ACTUAL

### 📁 ESTRUCTURA ACTUAL ANALIZADA

```
backend/src/agent/
├── graph.py           # ⭐ LÓGICA PRINCIPAL - Grafo de investigación
├── prompts.py         # ⭐ PROMPTS - Instrucciones para cada paso
├── configuration.py   # ⭐ CONFIGURACIÓN - Modelos y parámetros
├── tools_and_schemas.py # Esquemas de datos
├── state.py          # Estados del grafo
├── utils.py          # Utilidades (citas, URLs, etc.)
└── app.py            # API FastAPI
```

### 🔍 FUNCIONALIDADES IDENTIFICADAS

#### **1. Herramientas (Tools) Disponibles:**
- **Investigación Web**: Búsqueda y síntesis de información
- **Generación de Consultas**: Creación de queries optimizadas
- **Análisis y Reflexión**: Evaluación de resultados
- **Generación de Respuestas**: Síntesis final con citas

#### **2. Recursos (Resources) Potenciales:**
- **Configuración del Sistema**: Modelos, parámetros
- **Historial de Investigaciones**: Búsquedas anteriores
- **Métricas de Rendimiento**: Estadísticas de uso

#### **3. Prompts Reutilizables:**
- **Query Generation**: Para generar consultas de búsqueda
- **Web Research**: Para investigación web
- **Reflection**: Para análisis de resultados
- **Answer Synthesis**: Para síntesis final

### 🧬 COMPONENTES CLAVE A MIGRAR

1. **Lógica de Investigación** (`graph.py`)
2. **Sistema de Prompts** (`prompts.py`)
3. **Configuración** (`configuration.py`)
4. **Utilidades** (`utils.py`)
5. **Integración con Gemini** (Google Search API)

---

## 4. ARQUITECTURA OBJETIVO

### 🏗️ ESTRUCTURA DEL SERVIDOR MCP

```
mcp-research-server/
├── pyproject.toml              # Configuración UV/Python
├── Dockerfile                  # Imagen Docker
├── docker-compose.yml          # Orquestación
├── .env.example               # Variables de entorno
├── src/
│   ├── mcp_server.py          # ⭐ SERVIDOR MCP PRINCIPAL
│   ├── research/              # Lógica de investigación migrada
│   │   ├── __init__.py
│   │   ├── graph.py           # Grafo adaptado para MCP
│   │   ├── prompts.py         # Prompts como recursos MCP
│   │   ├── config.py          # Configuración MCP
│   │   └── utils.py           # Utilidades adaptadas
│   ├── tools/                 # Herramientas MCP
│   │   ├── __init__.py
│   │   ├── research_tool.py   # Tool principal de investigación
│   │   ├── query_tool.py      # Tool de generación de queries
│   │   └── analysis_tool.py   # Tool de análisis
│   ├── resources/             # Recursos MCP
│   │   ├── __init__.py
│   │   ├── config_resource.py # Configuración como recurso
│   │   └── history_resource.py # Historial de investigaciones
│   └── prompts/               # Prompts MCP
│       ├── __init__.py
│       ├── research_prompts.py
│       └── analysis_prompts.py
├── tests/                     # Tests del servidor MCP
│   ├── test_tools.py
│   ├── test_resources.py
│   └── test_integration.py
└── docs/                      # Documentación
    ├── README.md
    ├── API.md
    └── DEPLOYMENT.md
```

### 🔄 FLUJO DE DATOS MCP

```mermaid
sequenceDiagram
    participant Client as Cliente MCP
    participant Server as FastMCP Server
    participant Research as Research Engine
    participant Gemini as Google Gemini
    participant Search as Google Search

    Client->>Server: call_tool("research", {"topic": "AI trends"})
    Server->>Research: execute_research(topic)
    Research->>Gemini: generate_queries(topic)
    Gemini-->>Research: ["AI trends 2024", "machine learning advances"]
    Research->>Search: search_web(queries)
    Search-->>Research: search_results
    Research->>Gemini: analyze_results(results)
    Gemini-->>Research: analysis + follow_up_queries
    Research->>Search: search_web(follow_up_queries)
    Search-->>Research: additional_results
    Research->>Gemini: synthesize_answer(all_results)
    Gemini-->>Research: final_answer_with_citations
    Research-->>Server: research_result
    Server-->>Client: {"result": "comprehensive_answer", "sources": [...]}
```

---

## 5. IMPLEMENTACIÓN DETALLADA

### 📝 PASO 1: SERVIDOR MCP PRINCIPAL

```python
# src/mcp_server.py
from fastmcp import FastMCP
from research.config import ResearchConfig
from tools.research_tool import ResearchTool
from tools.query_tool import QueryTool
from tools.analysis_tool import AnalysisTool
from resources.config_resource import ConfigResource
from resources.history_resource import HistoryResource
from prompts.research_prompts import ResearchPrompts

# Crear servidor MCP
mcp = FastMCP(
    name="Research Agent MCP Server",
    instructions="""
    Servidor MCP especializado en investigación web avanzada.
    
    Capacidades:
    - Investigación web completa con múltiples iteraciones
    - Generación inteligente de consultas de búsqueda
    - Análisis y síntesis de resultados
    - Generación de respuestas con citas verificadas
    
    Herramientas disponibles:
    - research: Investigación completa sobre un tema
    - generate_queries: Generación de consultas optimizadas
    - analyze_results: Análisis de resultados de búsqueda
    
    Recursos disponibles:
    - config: Configuración del sistema
    - history: Historial de investigaciones
    """
)

# Configuración global
config = ResearchConfig()

# Registrar herramientas
research_tool = ResearchTool(config)
query_tool = QueryTool(config)
analysis_tool = AnalysisTool(config)

@mcp.tool
async def research(
    topic: str,
    max_iterations: int = 3,
    initial_queries: int = 3,
    model: str = "gemini-2.5-pro"
) -> dict:
    """
    Realiza una investigación web completa sobre un tema específico.
    
    Args:
        topic: Tema a investigar
        max_iterations: Máximo número de iteraciones de búsqueda
        initial_queries: Número de consultas iniciales
        model: Modelo de Gemini a usar
    
    Returns:
        dict: Resultado de la investigación con respuesta y fuentes
    """
    return await research_tool.execute(
        topic=topic,
        max_iterations=max_iterations,
        initial_queries=initial_queries,
        model=model
    )

@mcp.tool
async def generate_queries(
    topic: str,
    num_queries: int = 3,
    model: str = "gemini-2.0-flash"
) -> dict:
    """
    Genera consultas de búsqueda optimizadas para un tema.
    
    Args:
        topic: Tema para generar consultas
        num_queries: Número de consultas a generar
        model: Modelo de Gemini a usar
    
    Returns:
        dict: Lista de consultas con justificación
    """
    return await query_tool.execute(
        topic=topic,
        num_queries=num_queries,
        model=model
    )

@mcp.tool
async def analyze_results(
    topic: str,
    search_results: list,
    model: str = "gemini-2.5-flash"
) -> dict:
    """
    Analiza resultados de búsqueda e identifica brechas de conocimiento.
    
    Args:
        topic: Tema original de investigación
        search_results: Resultados de búsqueda a analizar
        model: Modelo de Gemini a usar
    
    Returns:
        dict: Análisis con brechas identificadas y consultas de seguimiento
    """
    return await analysis_tool.execute(
        topic=topic,
        search_results=search_results,
        model=model
    )

# Registrar recursos
@mcp.resource("config://system")
async def get_system_config() -> str:
    """Configuración actual del sistema de investigación"""
    return ConfigResource.get_config()

@mcp.resource("config://models")
async def get_models_config() -> str:
    """Configuración de modelos disponibles"""
    return ConfigResource.get_models()

@mcp.resource("history://recent/{limit}")
async def get_recent_history(limit: int = 10) -> str:
    """Historial reciente de investigaciones"""
    return HistoryResource.get_recent(limit)

@mcp.resource("history://search/{query}")
async def search_history(query: str) -> str:
    """Buscar en el historial de investigaciones"""
    return HistoryResource.search(query)

# Registrar prompts
@mcp.prompt
async def research_prompt(topic: str, context: str = "") -> str:
    """Genera un prompt para investigación web"""
    return ResearchPrompts.research_prompt(topic, context)

@mcp.prompt
async def analysis_prompt(topic: str, results: str) -> str:
    """Genera un prompt para análisis de resultados"""
    return ResearchPrompts.analysis_prompt(topic, results)

@mcp.prompt
async def synthesis_prompt(topic: str, all_results: str) -> str:
    """Genera un prompt para síntesis final"""
    return ResearchPrompts.synthesis_prompt(topic, all_results)

if __name__ == "__main__":
    # Configurar transporte según variables de entorno
    import os
    
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    
    if transport == "http":
        host = os.getenv("MCP_HOST", "0.0.0.0")
        port = int(os.getenv("MCP_PORT", "8000"))
        mcp.run(transport="http", host=host, port=port)
    else:
        mcp.run(transport="stdio")
```

### 🔧 PASO 2: HERRAMIENTA PRINCIPAL DE INVESTIGACIÓN

```python
# src/tools/research_tool.py
import asyncio
from typing import Dict, List, Any
from research.graph import ResearchGraph
from research.config import ResearchConfig

class ResearchTool:
    def __init__(self, config: ResearchConfig):
        self.config = config
        self.graph = ResearchGraph(config)
    
    async def execute(
        self,
        topic: str,
        max_iterations: int = 3,
        initial_queries: int = 3,
        model: str = "gemini-2.5-pro"
    ) -> Dict[str, Any]:
        """
        Ejecuta el proceso completo de investigación.
        """
        try:
            # Configurar parámetros de investigación
            research_config = {
                "configurable": {
                    "max_research_loops": max_iterations,
                    "number_of_initial_queries": initial_queries,
                    "answer_model": model,
                    "query_generator_model": "gemini-2.0-flash",
                    "reflection_model": "gemini-2.5-flash"
                }
            }
            
            # Ejecutar investigación usando el grafo existente
            result = await self.graph.ainvoke(
                {"messages": [{"role": "user", "content": topic}]},
                config=research_config
            )
            
            # Formatear resultado para MCP
            return {
                "success": True,
                "topic": topic,
                "answer": result["messages"][-1].content if result.get("messages") else "",
                "sources": result.get("sources_gathered", []),
                "search_queries": result.get("search_query", []),
                "research_loops": result.get("research_loop_count", 0),
                "model_used": model,
                "metadata": {
                    "iterations": max_iterations,
                    "initial_queries": initial_queries,
                    "total_sources": len(result.get("sources_gathered", []))
                }
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "topic": topic,
                "model_used": model
            }
```

### 🔍 PASO 3: HERRAMIENTA DE GENERACIÓN DE CONSULTAS

```python
# src/tools/query_tool.py
from typing import Dict, List, Any
from langchain_google_genai import ChatGoogleGenerativeAI
from research.prompts import query_writer_instructions
from research.utils import get_current_date
from research.tools_and_schemas import SearchQueryList

class QueryTool:
    def __init__(self, config):
        self.config = config
    
    async def execute(
        self,
        topic: str,
        num_queries: int = 3,
        model: str = "gemini-2.0-flash"
    ) -> Dict[str, Any]:
        """
        Genera consultas de búsqueda optimizadas.
        """
        try:
            # Inicializar modelo
            llm = ChatGoogleGenerativeAI(
                model=model,
                temperature=1.0,
                max_retries=2,
                api_key=self.config.gemini_api_key,
            )
            structured_llm = llm.with_structured_output(SearchQueryList)
            
            # Formatear prompt
            current_date = get_current_date()
            formatted_prompt = query_writer_instructions.format(
                current_date=current_date,
                research_topic=topic,
                number_queries=num_queries,
            )
            
            # Generar consultas
            result = structured_llm.invoke(formatted_prompt)
            
            return {
                "success": True,
                "topic": topic,
                "queries": result.query,
                "rationale": result.rationale,
                "model_used": model,
                "generated_at": current_date,
                "num_queries": len(result.query)
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "topic": topic,
                "model_used": model
            }
```

### 📊 PASO 4: CONFIGURACIÓN ADAPTADA

```python
# src/research/config.py
import os
from typing import Optional
from pydantic import BaseModel, Field

class ResearchConfig(BaseModel):
    """Configuración para el servidor MCP de investigación"""
    
    # API Keys
    gemini_api_key: str = Field(default_factory=lambda: os.getenv("GEMINI_API_KEY"))
    
    # Modelos por defecto
    query_generator_model: str = Field(default="gemini-2.0-flash")
    reflection_model: str = Field(default="gemini-2.5-flash")
    answer_model: str = Field(default="gemini-2.5-pro")
    
    # Parámetros de investigación
    number_of_initial_queries: int = Field(default=3)
    max_research_loops: int = Field(default=2)
    
    # Configuración MCP
    mcp_transport: str = Field(default="stdio")
    mcp_host: str = Field(default="0.0.0.0")
    mcp_port: int = Field(default=8000)
    
    # Logging
    log_level: str = Field(default="INFO")
    enable_debug: bool = Field(default=False)
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
    
    def validate_config(self) -> bool:
        """Valida que la configuración sea correcta"""
        if not self.gemini_api_key:
            raise ValueError("GEMINI_API_KEY is required")
        return True
```

### 📚 PASO 5: RECURSOS MCP

```python
# src/resources/config_resource.py
import json
from research.config import ResearchConfig

class ConfigResource:
    @staticmethod
    def get_config() -> str:
        """Retorna la configuración actual del sistema"""
        config = ResearchConfig()
        
        config_data = {
            "models": {
                "query_generator": config.query_generator_model,
                "reflection": config.reflection_model,
                "answer": config.answer_model
            },
            "parameters": {
                "initial_queries": config.number_of_initial_queries,
                "max_loops": config.max_research_loops
            },
            "transport": {
                "type": config.mcp_transport,
                "host": config.mcp_host,
                "port": config.mcp_port
            },
            "logging": {
                "level": config.log_level,
                "debug": config.enable_debug
            }
        }
        
        return json.dumps(config_data, indent=2)
    
    @staticmethod
    def get_models() -> str:
        """Retorna información sobre modelos disponibles"""
        models_info = {
            "available_models": {
                "gemini-2.0-flash": {
                    "description": "Modelo rápido para generación de consultas",
                    "use_case": "Query generation",
                    "speed": "fast",
                    "cost": "low"
                },
                "gemini-2.5-flash": {
                    "description": "Modelo balanceado para reflexión",
                    "use_case": "Analysis and reflection",
                    "speed": "medium",
                    "cost": "medium"
                },
                "gemini-2.5-pro": {
                    "description": "Modelo avanzado para síntesis final",
                    "use_case": "Final answer synthesis",
                    "speed": "slower",
                    "cost": "high"
                }
            },
            "recommended_usage": {
                "research": "gemini-2.5-pro",
                "quick_queries": "gemini-2.0-flash",
                "analysis": "gemini-2.5-flash"
            }
        }
        
        return json.dumps(models_info, indent=2)
```

---

## 6. CONFIGURACIÓN DOCKER

### 🐳 DOCKERFILE OPTIMIZADO

```dockerfile
# Dockerfile
FROM python:3.11-slim as base

# Instalar uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Configurar directorio de trabajo
WORKDIR /app

# Configurar variables de entorno para uv
ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# Copiar archivos de configuración
COPY pyproject.toml uv.lock ./

# Instalar dependencias
RUN uv sync --frozen --no-install-project --no-dev

# Copiar código fuente
COPY src/ ./src/

# Instalar el proyecto
RUN uv sync --frozen --no-dev

# Crear usuario no-root
RUN useradd -m -u 1000 mcpuser && chown -R mcpuser:mcpuser /app
USER mcpuser

# Configurar variables de entorno
ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONPATH="/app/src:$PYTHONPATH"

# Exponer puerto (solo para transporte HTTP)
EXPOSE 8000

# Comando por defecto (STDIO)
ENTRYPOINT ["uv", "run"]
CMD ["src/mcp_server.py"]
```

### 📋 PYPROJECT.TOML

```toml
[project]
name = "mcp-research-server"
version = "1.0.0"
description = "Servidor MCP para investigación web avanzada"
authors = [
    { name = "Tu Nombre", email = "tu@email.com" },
]
readme = "README.md"
license = { text = "MIT" }
requires-python = ">=3.11,<4.0"

dependencies = [
    "fastmcp>=2.11.0",
    "langchain>=0.3.19",
    "langchain-google-genai>=2.0.0",
    "google-genai>=0.8.0",
    "python-dotenv>=1.0.1",
    "pydantic>=2.5.0",
    "asyncio>=3.4.3",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "pytest-cov>=4.0.0",
    "black>=24.0.0",
    "isort>=5.13.0",
    "mypy>=1.8.0",
    "pre-commit>=3.6.0",
]

[build-system]
requires = ["setuptools>=73.0.0", "wheel"]
build-backend = "setuptools.build_meta"

[tool.uv]
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "pytest-cov>=4.0.0",
    "black>=24.0.0",
    "isort>=5.13.0",
    "mypy>=1.8.0",
]

[tool.black]
line-length = 88
target-version = ['py311']

[tool.isort]
profile = "black"
line_length = 88

[tool.mypy]
python_version = "3.11"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true

[tool.pytest.ini_options]
asyncio_mode = "auto"
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
```

### 🐙 DOCKER-COMPOSE.YML

```yaml
# docker-compose.yml
version: '3.8'

services:
  # Servidor MCP con transporte STDIO
  mcp-research-stdio:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: mcp-research-stdio
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - MCP_TRANSPORT=stdio
      - LOG_LEVEL=INFO
    volumes:
      - ./logs:/app/logs
      - ./data:/app/data
    stdin_open: true
    tty: true
    restart: unless-stopped

  # Servidor MCP con transporte HTTP
  mcp-research-http:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: mcp-research-http
    ports:
      - "8000:8000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - MCP_TRANSPORT=http
      - MCP_HOST=0.0.0.0
      - MCP_PORT=8000
      - LOG_LEVEL=INFO
    volumes:
      - ./logs:/app/logs
      - ./data:/app/data
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  # Servidor de desarrollo con hot-reload
  mcp-research-dev:
    build:
      context: .
      dockerfile: Dockerfile
      target: base
    container_name: mcp-research-dev
    ports:
      - "8001:8000"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - MCP_TRANSPORT=http
      - MCP_HOST=0.0.0.0
      - MCP_PORT=8000
      - LOG_LEVEL=DEBUG
      - ENABLE_DEBUG=true
    volumes:
      - ./src:/app/src
      - ./logs:/app/logs
      - ./data:/app/data
    command: ["uv", "run", "--reload", "src/mcp_server.py"]
    restart: unless-stopped

volumes:
  logs:
  data:

networks:
  default:
    name: mcp-research-network
```

### 🔧 VARIABLES DE ENTORNO

```bash
# .env.example
# API Keys (REQUERIDO)
GEMINI_API_KEY=your_gemini_api_key_here

# Configuración MCP
MCP_TRANSPORT=stdio  # stdio, http, sse
MCP_HOST=0.0.0.0
MCP_PORT=8000

# Configuración de modelos
QUERY_GENERATOR_MODEL=gemini-2.0-flash
REFLECTION_MODEL=gemini-2.5-flash
ANSWER_MODEL=gemini-2.5-pro

# Parámetros de investigación
NUMBER_OF_INITIAL_QUERIES=3
MAX_RESEARCH_LOOPS=2

# Logging
LOG_LEVEL=INFO  # DEBUG, INFO, WARNING, ERROR
ENABLE_DEBUG=false

# Paths
LOGS_PATH=./logs
DATA_PATH=./data
```

---

## 7. DEPLOYMENT CON UV

### 🚀 COMANDOS DE DEPLOYMENT

```bash
# 1. Clonar y configurar el proyecto
git clone <tu-repo> mcp-research-server
cd mcp-research-server

# 2. Configurar variables de entorno
cp .env.example .env
# Editar .env con tu GEMINI_API_KEY

# 3. Instalar dependencias con UV
uv sync

# 4. Ejecutar en modo desarrollo
uv run src/mcp_server.py

# 5. Ejecutar con transporte HTTP
MCP_TRANSPORT=http MCP_PORT=8000 uv run src/mcp_server.py

# 6. Ejecutar tests
uv run pytest

# 7. Build Docker image
docker build -t mcp-research-server .

# 8. Ejecutar con Docker (STDIO)
docker run -it --rm \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  mcp-research-server

# 9. Ejecutar con Docker (HTTP)
docker run -d \
  -p 8000:8000 \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  -e MCP_TRANSPORT=http \
  --name mcp-research \
  mcp-research-server

# 10. Ejecutar con Docker Compose
docker-compose up -d mcp-research-http
```

### 📦 SCRIPT DE DEPLOYMENT AUTOMATIZADO

```bash
#!/bin/bash
# deploy.sh

set -e

echo "🚀 Deploying MCP Research Server..."

# Verificar que UV está instalado
if ! command -v uv &> /dev/null; then
    echo "❌ UV is not installed. Please install it first."
    exit 1
fi

# Verificar variables de entorno
if [ -z "$GEMINI_API_KEY" ]; then
    echo "❌ GEMINI_API_KEY environment variable is required"
    exit 1
fi

# Instalar dependencias
echo "📦 Installing dependencies..."
uv sync

# Ejecutar tests
echo "🧪 Running tests..."
uv run pytest

# Build Docker image
echo "🐳 Building Docker image..."
docker build -t mcp-research-server:latest .

# Deployment según el modo
MODE=${1:-stdio}

case $MODE in
    "stdio")
        echo "📡 Deploying with STDIO transport..."
        docker run -it --rm \
            -e GEMINI_API_KEY=$GEMINI_API_KEY \
            -e MCP_TRANSPORT=stdio \
            --name mcp-research-stdio \
            mcp-research-server:latest
        ;;
    "http")
        echo "🌐 Deploying with HTTP transport..."
        docker run -d \
            -p 8000:8000 \
            -e GEMINI_API_KEY=$GEMINI_API_KEY \
            -e MCP_TRANSPORT=http \
            -e MCP_HOST=0.0.0.0 \
            -e MCP_PORT=8000 \
            --name mcp-research-http \
            mcp-research-server:latest
        echo "✅ Server running at http://localhost:8000"
        ;;
    "compose")
        echo "🐙 Deploying with Docker Compose..."
        docker-compose up -d
        echo "✅ Services started with Docker Compose"
        ;;
    *)
        echo "❌ Invalid mode. Use: stdio, http, or compose"
        exit 1
        ;;
esac

echo "🎉 Deployment completed!"
```

---

## 8. TESTING Y VALIDACIÓN

### 🧪 TESTS UNITARIOS

```python
# tests/test_tools.py
import pytest
from unittest.mock import AsyncMock, patch
from src.tools.research_tool import ResearchTool
from src.tools.query_tool import QueryTool
from src.research.config import ResearchConfig

@pytest.fixture
def config():
    return ResearchConfig(
        gemini_api_key="test_key",
        number_of_initial_queries=2,
        max_research_loops=1
    )

@pytest.fixture
def research_tool(config):
    return ResearchTool(config)

@pytest.fixture
def query_tool(config):
    return QueryTool(config)

@pytest.mark.asyncio
async def test_research_tool_success(research_tool):
    """Test successful research execution"""
    with patch.object(research_tool.graph, 'ainvoke') as mock_invoke:
        mock_invoke.return_value = {
            "messages": [{"role": "assistant", "content": "Test answer"}],
            "sources_gathered": [{"url": "test.com", "title": "Test"}],
            "search_query": ["test query"],
            "research_loop_count": 1
        }
        
        result = await research_tool.execute("test topic")
        
        assert result["success"] is True
        assert result["topic"] == "test topic"
        assert "Test answer" in result["answer"]
        assert len(result["sources"]) == 1

@pytest.mark.asyncio
async def test_query_tool_success(query_tool):
    """Test successful query generation"""
    with patch('src.tools.query_tool.ChatGoogleGenerativeAI') as mock_llm:
        mock_structured = AsyncMock()
        mock_structured.invoke.return_value = AsyncMock(
            query=["query 1", "query 2"],
            rationale="Test rationale"
        )
        mock_llm.return_value.with_structured_output.return_value = mock_structured
        
        result = await query_tool.execute("test topic", num_queries=2)
        
        assert result["success"] is True
        assert result["topic"] == "test topic"
        assert len(result["queries"]) == 2
        assert result["rationale"] == "Test rationale"

@pytest.mark.asyncio
async def test_research_tool_error_handling(research_tool):
    """Test error handling in research tool"""
    with patch.object(research_tool.graph, 'ainvoke') as mock_invoke:
        mock_invoke.side_effect = Exception("Test error")
        
        result = await research_tool.execute("test topic")
        
        assert result["success"] is False
        assert "Test error" in result["error"]
        assert result["topic"] == "test topic"
```

### 🔌 TESTS DE INTEGRACIÓN MCP

```python
# tests/test_integration.py
import pytest
import asyncio
from fastmcp import Client
from src.mcp_server import mcp

@pytest.mark.asyncio
async def test_mcp_server_tools():
    """Test MCP server tools integration"""
    async with Client(mcp) as client:
        # Test list tools
        tools = await client.list_tools()
        tool_names = [tool.name for tool in tools]
        
        assert "research" in tool_names
        assert "generate_queries" in tool_names
        assert "analyze_results" in tool_names

@pytest.mark.asyncio
async def test_research_tool_via_mcp():
    """Test research tool through MCP client"""
    async with Client(mcp) as client:
        # Mock the actual research to avoid API calls
        with patch('src.tools.research_tool.ResearchTool.execute') as mock_execute:
            mock_execute.return_value = {
                "success": True,
                "topic": "test",
                "answer": "Test answer",
                "sources": []
            }
            
            result = await client.call_tool("research", {
                "topic": "test topic",
                "max_iterations": 1
            })
            
            assert result is not None
            # Verify the tool was called with correct parameters
            mock_execute.assert_called_once()

@pytest.mark.asyncio
async def test_mcp_resources():
    """Test MCP resources"""
    async with Client(mcp) as client:
        # Test list resources
        resources = await client.list_resources()
        resource_uris = [resource.uri for resource in resources]
        
        assert "config://system" in resource_uris
        assert "config://models" in resource_uris
        
        # Test read resource
        config_resource = await client.read_resource("config://system")
        assert config_resource is not None
```

### 🎯 SCRIPT DE VALIDACIÓN COMPLETA

```bash
#!/bin/bash
# validate.sh

echo "🔍 Validating MCP Research Server..."

# 1. Verificar estructura de archivos
echo "📁 Checking file structure..."
required_files=(
    "src/mcp_server.py"
    "src/tools/research_tool.py"
    "src/tools/query_tool.py"
    "src/research/config.py"
    "pyproject.toml"
    "Dockerfile"
)

for file in "${required_files[@]}"; do
    if [ ! -f "$file" ]; then
        echo "❌ Missing required file: $file"
        exit 1
    fi
done
echo "✅ File structure OK"

# 2. Verificar variables de entorno
echo "🔧 Checking environment variables..."
if [ -z "$GEMINI_API_KEY" ]; then
    echo "❌ GEMINI_API_KEY is not set"
    exit 1
fi
echo "✅ Environment variables OK"

# 3. Instalar dependencias
echo "📦 Installing dependencies..."
uv sync

# 4. Ejecutar tests
echo "🧪 Running tests..."
uv run pytest -v

# 5. Verificar sintaxis Python
echo "🐍 Checking Python syntax..."
uv run python -m py_compile src/mcp_server.py

# 6. Test de importación
echo "📥 Testing imports..."
uv run python -c "from src.mcp_server import mcp; print('✅ Imports OK')"

# 7. Build Docker image
echo "🐳 Building Docker image..."
docker build -t mcp-research-server:test .

# 8. Test básico del servidor MCP
echo "🔌 Testing MCP server..."
timeout 10s uv run python -c "
from src.mcp_server import mcp
print('✅ MCP server can be instantiated')
print(f'Tools: {len(mcp._tools)}')
print(f'Resources: {len(mcp._resources)}')
print(f'Prompts: {len(mcp._prompts)}')
"

echo "🎉 All validations passed!"
```

---

## 9. CONFIGURACIÓN DE CLIENTES MCP

### 🖥️ CLAUDE DESKTOP

```json
// ~/.config/claude-desktop/claude_desktop_config.json
{
  "mcpServers": {
    "research-server": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "GEMINI_API_KEY=your_api_key_here",
        "mcp-research-server:latest"
      ]
    }
  }
}
```

### 🔧 LM STUDIO

```json
// LM Studio MCP Configuration
{
  "name": "Research Server",
  "description": "Advanced web research capabilities",
  "transport": {
    "type": "stdio",
    "command": "docker",
    "args": [
      "run", "-i", "--rm",
      "-e", "GEMINI_API_KEY=your_api_key_here",
      "mcp-research-server:latest"
    ]
  }
}
```

### 🐍 CLIENTE PYTHON PERSONALIZADO

```python
# client_example.py
import asyncio
from fastmcp import Client

async def main():
    # Configuración para servidor HTTP
    config = {
        "mcpServers": {
            "research": {
                "url": "http://localhost:8000/mcp"
            }
        }
    }
    
    # Configuración para servidor STDIO con Docker
    # config = {
    #     "mcpServers": {
    #         "research": {
    #             "transport": "stdio",
    #             "command": "docker",
    #             "args": [
    #                 "run", "-i", "--rm",
    #                 "-e", f"GEMINI_API_KEY={os.getenv('GEMINI_API_KEY')}",
    #                 "mcp-research-server:latest"
    #             ]
    #         }
    #     }
    # }
    
    async with Client(config) as client:
        # Listar herramientas disponibles
        tools = await client.list_tools()
        print("Available tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        
        # Realizar investigación
        print("\n🔍 Starting research...")
        result = await client.call_tool("research", {
            "topic": "Latest developments in AI and machine learning 2024",
            "max_iterations": 2,
            "initial_queries": 3
        })
        
        print(f"Research completed: {result}")
        
        # Generar consultas específicas
        print("\n📝 Generating queries...")
        queries = await client.call_tool("generate_queries", {
            "topic": "Quantum computing applications",
            "num_queries": 5
        })
        
        print(f"Generated queries: {queries}")
        
        # Leer configuración
        print("\n⚙️ Reading configuration...")
        config_resource = await client.read_resource("config://system")
        print(f"System config: {config_resource}")

if __name__ == "__main__":
    asyncio.run(main())
```

### 🌐 CLIENTE WEB (OPCIONAL)

```html
<!-- web_client.html -->
<!DOCTYPE html>
<html>
<head>
    <title>MCP Research Client</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        .container { max-width: 800px; margin: 0 auto; }
        .input-group { margin: 10px 0; }
        .result { background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }
        button { background: #007cba; color: white; padding: 10px 20px; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background: #005a87; }
        input, textarea { width: 100%; padding: 8px; margin: 5px 0; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔍 MCP Research Server Client</h1>
        
        <div class="input-group">
            <label>Research Topic:</label>
            <input type="text" id="topic" placeholder="Enter research topic..." />
        </div>
        
        <div class="input-group">
            <label>Max Iterations:</label>
            <input type="number" id="iterations" value="2" min="1" max="5" />
        </div>
        
        <div class="input-group">
            <button onclick="startResearch()">Start Research</button>
            <button onclick="generateQueries()">Generate Queries</button>
        </div>
        
        <div id="results"></div>
    </div>

    <script>
        const SERVER_URL = 'http://localhost:8000';
        
        async function callMCPTool(tool, params) {
            try {
                const response = await fetch(`${SERVER_URL}/mcp/tools/${tool}`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(params)
                });
                return await response.json();
            } catch (error) {
                return { error: error.message };
            }
        }
        
        async function startResearch() {
            const topic = document.getElementById('topic').value;
            const iterations = parseInt(document.getElementById('iterations').value);
            
            if (!topic) {
                alert('Please enter a research topic');
                return;
            }
            
            const resultsDiv = document.getElementById('results');
            resultsDiv.innerHTML = '<div class="result">🔍 Researching...</div>';
            
            const result = await callMCPTool('research', {
                topic: topic,
                max_iterations: iterations,
                initial_queries: 3
            });
            
            resultsDiv.innerHTML = `
                <div class="result">
                    <h3>Research Results</h3>
                    <p><strong>Topic:</strong> ${result.topic}</p>
                    <p><strong>Success:</strong> ${result.success}</p>
                    ${result.success ? `
                        <p><strong>Answer:</strong> ${result.answer}</p>
                        <p><strong>Sources:</strong> ${result.sources.length}</p>
                        <p><strong>Queries Used:</strong> ${result.search_queries.length}</p>
                    ` : `
                        <p><strong>Error:</strong> ${result.error}</p>
                    `}
                </div>
            `;
        }
        
        async function generateQueries() {
            const topic = document.getElementById('topic').value;
            
            if (!topic) {
                alert('Please enter a research topic');
                return;
            }
            
            const resultsDiv = document.getElementById('results');
            resultsDiv.innerHTML = '<div class="result">📝 Generating queries...</div>';
            
            const result = await callMCPTool('generate_queries', {
                topic: topic,
                num_queries: 5
            });
            
            resultsDiv.innerHTML = `
                <div class="result">
                    <h3>Generated Queries</h3>
                    <p><strong>Topic:</strong> ${result.topic}</p>
                    ${result.success ? `
                        <p><strong>Rationale:</strong> ${result.rationale}</p>
                        <ul>
                            ${result.queries.map(q => `<li>${q}</li>`).join('')}
                        </ul>
                    ` : `
                        <p><strong>Error:</strong> ${result.error}</p>
                    `}
                </div>
            `;
        }
    </script>
</body>
</html>
```

---

## 10. MONITOREO Y MANTENIMIENTO

### 📊 LOGGING Y MÉTRICAS

```python
# src/utils/monitoring.py
import logging
import time
import json
from typing import Dict, Any
from functools import wraps
from datetime import datetime

class MCPLogger:
    def __init__(self, name: str = "mcp-research-server"):
        self.logger = logging.getLogger(name)
        self.setup_logging()
    
    def setup_logging(self):
        """Configurar logging estructurado"""
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        
        # File handler
        file_handler = logging.FileHandler('/app/logs/mcp-server.log')
        file_handler.setFormatter(formatter)
        self.logger.addHandler(file_handler)
        
        self.logger.setLevel(logging.INFO)
    
    def log_tool_execution(self, tool_name: str, params: Dict[str, Any], 
                          result: Dict[str, Any], duration: float):
        """Log de ejecución de herramientas"""
        log_data = {
            "event": "tool_execution",
            "tool": tool_name,
            "params": params,
            "success": result.get("success", False),
            "duration_ms": round(duration * 1000, 2),
            "timestamp": datetime.utcnow().isoformat()
        }
        
        if result.get("success"):
            self.logger.info(f"Tool executed successfully: {json.dumps(log_data)}")
        else:
            log_data["error"] = result.get("error", "Unknown error")
            self.logger.error(f"Tool execution failed: {json.dumps(log_data)}")

def monitor_tool_execution(logger: MCPLogger):
    """Decorator para monitorear ejecución de herramientas"""
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            start_time = time.time()
            tool_name = func.__name__
            
            try:
                result = await func(*args, **kwargs)
                duration = time.time() - start_time
                logger.log_tool_execution(tool_name, kwargs, result, duration)
                return result
            except Exception as e:
                duration = time.time() - start_time
                error_result = {"success": False, "error": str(e)}
                logger.log_tool_execution(tool_name, kwargs, error_result, duration)
                raise
        
        return wrapper
    return decorator
```

### 🔍 HEALTH CHECKS

```python
# src/utils/health.py
import asyncio
import os
from typing import Dict, Any
from datetime import datetime

class HealthChecker:
    def __init__(self, config):
        self.config = config
    
    async def check_health(self) -> Dict[str, Any]:
        """Verificación completa de salud del sistema"""
        health_status = {
            "status": "healthy",
            "timestamp": datetime.utcnow().isoformat(),
            "checks": {}
        }
        
        # Check API key
        health_status["checks"]["gemini_api"] = await self._check_gemini_api()
        
        # Check disk space
        health_status["checks"]["disk_space"] = self._check_disk_space()
        
        # Check memory usage
        health_status["checks"]["memory"] = self._check_memory()
        
        # Check configuration
        health_status["checks"]["config"] = self._check_config()
        
        # Determinar estado general
        failed_checks = [
            check for check in health_status["checks"].values() 
            if not check["healthy"]
        ]
        
        if failed_checks:
            health_status["status"] = "unhealthy"
            health_status["failed_checks"] = len(failed_checks)
        
        return health_status
    
    async def _check_gemini_api(self) -> Dict[str, Any]:
        """Verificar conectividad con Gemini API"""
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            
            llm = ChatGoogleGenerativeAI(
                model="gemini-2.0-flash",
                api_key=self.config.gemini_api_key,
            )
            
            # Test simple
            await asyncio.wait_for(
                llm.ainvoke("Hello"), 
                timeout=10.0
            )
            
            return {"healthy": True, "message": "Gemini API accessible"}
        except Exception as e:
            return {"healthy": False, "error": str(e)}
    
    def _check_disk_space(self) -> Dict[str, Any]:
        """Verificar espacio en disco"""
        try:
            import shutil
            total, used, free = shutil.disk_usage("/app")
            
            free_percent = (free / total) * 100
            
            return {
                "healthy": free_percent > 10,  # Al menos 10% libre
                "free_percent": round(free_percent, 2),
                "free_gb": round(free / (1024**3), 2),
                "total_gb": round(total / (1024**3), 2)
            }
        except Exception as e:
            return {"healthy": False, "error": str(e)}
    
    def _check_memory(self) -> Dict[str, Any]:
        """Verificar uso de memoria"""
        try:
            import psutil
            memory = psutil.virtual_memory()
            
            return {
                "healthy": memory.percent < 90,  # Menos del 90% usado
                "used_percent": memory.percent,
                "available_gb": round(memory.available / (1024**3), 2),
                "total_gb": round(memory.total / (1024**3), 2)
            }
        except Exception as e:
            return {"healthy": False, "error": str(e)}
    
    def _check_config(self) -> Dict[str, Any]:
        """Verificar configuración"""
        try:
            self.config.validate_config()
            return {"healthy": True, "message": "Configuration valid"}
        except Exception as e:
            return {"healthy": False, "error": str(e)}
```

### 📈 DASHBOARD DE MONITOREO

```python
# src/utils/dashboard.py
import json
from datetime import datetime, timedelta
from typing import Dict, List, Any

class MCPDashboard:
    def __init__(self):
        self.metrics = {
            "tool_executions": [],
            "errors": [],
            "performance": []
        }
    
    def record_tool_execution(self, tool_name: str, duration: float, 
                            success: bool, params: Dict[str, Any]):
        """Registrar ejecución de herramienta"""
        self.metrics["tool_executions"].append({
            "tool": tool_name,
            "duration": duration,
            "success": success,
            "timestamp": datetime.utcnow().isoformat(),
            "params_size": len(json.dumps(params))
        })
        
        # Mantener solo últimas 1000 ejecuciones
        if len(self.metrics["tool_executions"]) > 1000:
            self.metrics["tool_executions"] = self.metrics["tool_executions"][-1000:]
    
    def record_error(self, error: str, context: Dict[str, Any]):
        """Registrar error"""
        self.metrics["errors"].append({
            "error": error,
            "context": context,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        # Mantener solo últimos 100 errores
        if len(self.metrics["errors"]) > 100:
            self.metrics["errors"] = self.metrics["errors"][-100:]
    
    def get_stats(self, hours: int = 24) -> Dict[str, Any]:
        """Obtener estadísticas de las últimas N horas"""
        cutoff = datetime.utcnow() - timedelta(hours=hours)
        cutoff_str = cutoff.isoformat()
        
        # Filtrar datos recientes
        recent_executions = [
            ex for ex in self.metrics["tool_executions"]
            if ex["timestamp"] > cutoff_str
        ]
        
        recent_errors = [
            err for err in self.metrics["errors"]
            if err["timestamp"] > cutoff_str
        ]
        
        # Calcular estadísticas
        total_executions = len(recent_executions)
        successful_executions = len([ex for ex in recent_executions if ex["success"]])
        
        avg_duration = 0
        if recent_executions:
            avg_duration = sum(ex["duration"] for ex in recent_executions) / len(recent_executions)
        
        # Estadísticas por herramienta
        tool_stats = {}
        for execution in recent_executions:
            tool = execution["tool"]
            if tool not in tool_stats:
                tool_stats[tool] = {"count": 0, "success": 0, "avg_duration": 0}
            
            tool_stats[tool]["count"] += 1
            if execution["success"]:
                tool_stats[tool]["success"] += 1
        
        # Calcular promedios
        for tool, stats in tool_stats.items():
            tool_executions = [ex for ex in recent_executions if ex["tool"] == tool]
            stats["avg_duration"] = sum(ex["duration"] for ex in tool_executions) / len(tool_executions)
            stats["success_rate"] = stats["success"] / stats["count"] * 100
        
        return {
            "period_hours": hours,
            "total_executions": total_executions,
            "successful_executions": successful_executions,
            "success_rate": (successful_executions / total_executions * 100) if total_executions > 0 else 0,
            "error_count": len(recent_errors),
            "avg_duration_seconds": round(avg_duration, 3),
            "tool_stats": tool_stats,
            "recent_errors": recent_errors[-5:],  # Últimos 5 errores
            "generated_at": datetime.utcnow().isoformat()
        }
```

### 🚨 ALERTAS Y NOTIFICACIONES

```python
# src/utils/alerts.py
import asyncio
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, Any, Optional

class AlertManager:
    def __init__(self, config):
        self.config = config
        self.alert_thresholds = {
            "error_rate": 10,  # % de errores
            "avg_duration": 30,  # segundos
            "disk_space": 10,  # % libre
            "memory_usage": 90  # % usado
        }
    
    async def check_alerts(self, stats: Dict[str, Any], health: Dict[str, Any]):
        """Verificar condiciones de alerta"""
        alerts = []
        
        # Check error rate
        if stats["error_count"] > 0:
            error_rate = (stats["error_count"] / stats["total_executions"]) * 100
            if error_rate > self.alert_thresholds["error_rate"]:
                alerts.append({
                    "type": "high_error_rate",
                    "severity": "warning",
                    "message": f"Error rate is {error_rate:.1f}% (threshold: {self.alert_thresholds['error_rate']}%)",
                    "value": error_rate
                })
        
        # Check average duration
        if stats["avg_duration_seconds"] > self.alert_thresholds["avg_duration"]:
            alerts.append({
                "type": "slow_performance",
                "severity": "warning",
                "message": f"Average duration is {stats['avg_duration_seconds']:.1f}s (threshold: {self.alert_thresholds['avg_duration']}s)",
                "value": stats["avg_duration_seconds"]
            })
        
        # Check disk space
        disk_check = health["checks"].get("disk_space", {})
        if not disk_check.get("healthy", True):
            alerts.append({
                "type": "low_disk_space",
                "severity": "critical",
                "message": f"Disk space is {disk_check.get('free_percent', 0):.1f}% free (threshold: {self.alert_thresholds['disk_space']}%)",
                "value": disk_check.get("free_percent", 0)
            })
        
        # Check memory usage
        memory_check = health["checks"].get("memory", {})
        if not memory_check.get("healthy", True):
            alerts.append({
                "type": "high_memory_usage",
                "severity": "critical",
                "message": f"Memory usage is {memory_check.get('used_percent', 0):.1f}% (threshold: {self.alert_thresholds['memory_usage']}%)",
                "value": memory_check.get("used_percent", 0)
            })
        
        # Enviar alertas si las hay
        for alert in alerts:
            await self.send_alert(alert)
        
        return alerts
    
    async def send_alert(self, alert: Dict[str, Any]):
        """Enviar alerta (email, webhook, etc.)"""
        # Log alert
        print(f"🚨 ALERT [{alert['severity'].upper()}]: {alert['message']}")
        
        # Aquí puedes agregar integración con:
        # - Email
        # - Slack
        # - Discord
        # - PagerDuty
        # - Webhooks personalizados
        
        # Ejemplo de email (opcional)
        if hasattr(self.config, 'alert_email') and self.config.alert_email:
            await self._send_email_alert(alert)
    
    async def _send_email_alert(self, alert: Dict[str, Any]):
        """Enviar alerta por email"""
        try:
            msg = MIMEMultipart()
            msg['From'] = self.config.smtp_from
            msg['To'] = self.config.alert_email
            msg['Subject'] = f"MCP Research Server Alert: {alert['type']}"
            
            body = f"""
            Alert Details:
            - Type: {alert['type']}
            - Severity: {alert['severity']}
            - Message: {alert['message']}
            - Value: {alert.get('value', 'N/A')}
            - Timestamp: {alert.get('timestamp', 'N/A')}
            
            Please check the server status and take appropriate action.
            """
            
            msg.attach(MIMEText(body, 'plain'))
            
            server = smtplib.SMTP(self.config.smtp_host, self.config.smtp_port)
            server.starttls()
            server.login(self.config.smtp_user, self.config.smtp_password)
            text = msg.as_string()
            server.sendmail(self.config.smtp_from, self.config.alert_email, text)
            server.quit()
            
        except Exception as e:
            print(f"Failed to send email alert: {e}")
```

---

## 🎯 RESUMEN Y PRÓXIMOS PASOS

### ✅ LO QUE HEMOS PLANIFICADO

1. **✅ Análisis Completo**: Entendimiento profundo de tu sistema actual
2. **✅ Arquitectura MCP**: Diseño de servidor MCP usando FastMCP
3. **✅ Implementación Detallada**: Código completo para migrar funcionalidad
4. **✅ Configuración Docker**: Deployment con Docker y UV
5. **✅ Testing Completo**: Tests unitarios e integración
6. **✅ Configuración Clientes**: Claude Desktop, LM Studio, clientes custom
7. **✅ Monitoreo**: Logging, métricas, health checks, alertas

### 🚀 PASOS PARA IMPLEMENTAR

#### **FASE 1: SETUP INICIAL (1-2 días)**
```bash
# 1. Crear estructura del proyecto
mkdir mcp-research-server
cd mcp-research-server

# 2. Copiar archivos del sistema actual
cp -r ../backend/src/agent ./src/research

# 3. Crear archivos de configuración
touch pyproject.toml Dockerfile docker-compose.yml .env
```

#### **FASE 2: IMPLEMENTACIÓN CORE (3-5 días)**
```bash
# 1. Implementar servidor MCP principal
# 2. Migrar lógica de investigación
# 3. Crear herramientas MCP
# 4. Configurar recursos y prompts
```

#### **FASE 3: TESTING Y DEPLOYMENT (2-3 días)**
```bash
# 1. Escribir tests
# 2. Configurar Docker
# 3. Probar con clientes MCP
# 4. Configurar monitoreo
```

#### **FASE 4: PRODUCCIÓN (1-2 días)**
```bash
# 1. Deployment final
# 2. Configuración de alertas
# 3. Documentación
# 4. Training de usuarios
```

### 🎁 BENEFICIOS ESPERADOS

1. **🔌 Universalidad**: Tu sistema funcionará con cualquier cliente MCP
2. **📈 Escalabilidad**: Fácil agregar nuevas funcionalidades
3. **🛠️ Mantenibilidad**: Código limpio y bien estructurado
4. **🔒 Robustez**: Monitoreo, logging y alertas incluidos
5. **🚀 Performance**: Optimizado para producción

### 📞 SOPORTE CONTINUO

- **Documentación completa** incluida
- **Tests automatizados** para validación
- **Monitoreo en tiempo real** del sistema
- **Alertas automáticas** para problemas
- **Configuración flexible** para diferentes entornos

¡Tu sistema de investigación estará disponible como un servidor MCP profesional y escalable! 🎉