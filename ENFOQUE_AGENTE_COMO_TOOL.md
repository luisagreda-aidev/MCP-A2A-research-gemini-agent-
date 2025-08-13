# 🤖 ENFOQUE: AGENTE COMPLETO COMO HERRAMIENTA MCP

## 🎯 CONCEPTO PRINCIPAL

En lugar de exponer herramientas individuales, exponemos **el agente completo de investigación como una sola herramienta MCP**. Esto permite que otros agentes llamen a nuestro agente y reciban el resultado completo del flujo de investigación.

## 🔄 FLUJO DE TRABAJO

```mermaid
graph TB
    subgraph "Cliente/Agente Externo"
        CA[Agente Cliente]
    end
    
    subgraph "Servidor MCP"
        TOOL[research_agent Tool]
    end
    
    subgraph "Agente de Investigación Interno"
        GRAPH[LangGraph Completo]
        GQ[Generate Queries]
        WR[Web Research]
        REF[Reflection]
        FA[Finalize Answer]
    end
    
    subgraph "APIs Externas"
        GEMINI[Google Gemini]
        SEARCH[Google Search]
    end
    
    CA -->|"call_tool('research_agent', {'query': 'AI trends'})"| TOOL
    TOOL --> GRAPH
    GRAPH --> GQ
    GQ --> WR
    WR --> REF
    REF --> FA
    
    GQ --> GEMINI
    WR --> SEARCH
    REF --> GEMINI
    FA --> GEMINI
    
    FA --> GRAPH
    GRAPH --> TOOL
    TOOL -->|"Complete research result"| CA
```

## 📝 IMPLEMENTACIÓN PRINCIPAL

### 🚀 SERVIDOR MCP SIMPLIFICADO

```python
# src/mcp_server.py
from fastmcp import FastMCP, Context
from research.graph import graph  # Tu grafo existente
from research.configuration import Configuration
from research.utils import get_research_topic
from langchain_core.messages import HumanMessage
import os
import json

# Crear servidor MCP
mcp = FastMCP(
    name="Research Agent MCP Server",
    instructions="""
    Servidor MCP que expone un agente de investigación completo.
    
    El agente ejecuta un flujo completo de investigación web que incluye:
    - Generación inteligente de consultas de búsqueda
    - Búsqueda web iterativa con Google Search
    - Análisis y reflexión sobre resultados
    - Síntesis final con citas verificadas
    
    Herramienta principal:
    - research_agent: Ejecuta investigación completa sobre cualquier tema
    """
)

@mcp.tool
async def research_agent(
    query: str,
    max_research_loops: int = 2,
    initial_queries: int = 3,
    model: str = "gemini-2.5-pro",
    ctx: Context = None
) -> dict:
    """
    Agente de investigación completo que ejecuta todo el flujo de LangGraph.
    
    Este agente realiza investigación web avanzada siguiendo un proceso iterativo:
    1. Genera consultas de búsqueda optimizadas
    2. Realiza búsquedas web con Google Search API
    3. Analiza resultados e identifica brechas de conocimiento
    4. Ejecuta búsquedas adicionales si es necesario
    5. Sintetiza una respuesta final con citas
    
    Args:
        query: Pregunta o tema a investigar
        max_research_loops: Máximo número de iteraciones de investigación (1-5)
        initial_queries: Número de consultas iniciales a generar (1-10)
        model: Modelo de Gemini para síntesis final
        
    Returns:
        dict: Resultado completo de la investigación con respuesta y fuentes
        
    Example:
        {
            "success": true,
            "query": "Latest AI developments 2024",
            "answer": "Comprehensive answer with citations...",
            "sources": [{"url": "...", "title": "..."}],
            "metadata": {
                "research_loops": 2,
                "total_queries": 5,
                "sources_count": 12,
                "model_used": "gemini-2.5-pro"
            }
        }
    """
    try:
        # Log inicio de investigación
        if ctx:
            await ctx.info(f"🔍 Starting research on: {query}")
        
        # Configurar parámetros del grafo
        config = {
            "configurable": {
                "max_research_loops": max_research_loops,
                "number_of_initial_queries": initial_queries,
                "answer_model": model,
                "query_generator_model": "gemini-2.0-flash",
                "reflection_model": "gemini-2.5-flash"
            }
        }
        
        # Preparar input para el grafo
        input_data = {
            "messages": [HumanMessage(content=query)]
        }
        
        # Log configuración
        if ctx:
            await ctx.info(f"⚙️ Config: {max_research_loops} loops, {initial_queries} initial queries")
        
        # Ejecutar el grafo completo
        if ctx:
            await ctx.info("🚀 Executing research graph...")
        
        result = await graph.ainvoke(input_data, config)
        
        # Extraer respuesta final
        final_message = result.get("messages", [])[-1] if result.get("messages") else None
        answer = final_message.content if final_message else "No answer generated"
        
        # Preparar resultado estructurado
        research_result = {
            "success": True,
            "query": query,
            "answer": answer,
            "sources": result.get("sources_gathered", []),
            "search_queries": result.get("search_query", []),
            "web_research_results": result.get("web_research_result", []),
            "metadata": {
                "research_loops": result.get("research_loop_count", 0),
                "total_queries": len(result.get("search_query", [])),
                "sources_count": len(result.get("sources_gathered", [])),
                "model_used": model,
                "initial_queries": initial_queries,
                "max_loops_configured": max_research_loops
            }
        }
        
        # Log resultado
        if ctx:
            await ctx.info(f"✅ Research completed: {research_result['metadata']['sources_count']} sources, {research_result['metadata']['research_loops']} loops")
        
        return research_result
        
    except Exception as e:
        error_result = {
            "success": False,
            "query": query,
            "error": str(e),
            "error_type": type(e).__name__,
            "metadata": {
                "model_used": model,
                "initial_queries": initial_queries,
                "max_loops_configured": max_research_loops
            }
        }
        
        # Log error
        if ctx:
            await ctx.error(f"❌ Research failed: {str(e)}")
        
        return error_result

# Herramientas adicionales opcionales (más granulares)
@mcp.tool
async def quick_research(
    query: str,
    ctx: Context = None
) -> dict:
    """
    Investigación rápida con configuración optimizada para velocidad.
    
    Args:
        query: Pregunta o tema a investigar
        
    Returns:
        dict: Resultado de investigación rápida
    """
    return await research_agent(
        query=query,
        max_research_loops=1,
        initial_queries=2,
        model="gemini-2.0-flash",
        ctx=ctx
    )

@mcp.tool
async def deep_research(
    query: str,
    ctx: Context = None
) -> dict:
    """
    Investigación profunda con configuración optimizada para calidad.
    
    Args:
        query: Pregunta o tema a investigar
        
    Returns:
        dict: Resultado de investigación profunda
    """
    return await research_agent(
        query=query,
        max_research_loops=3,
        initial_queries=5,
        model="gemini-2.5-pro",
        ctx=ctx
    )

# Recursos informativos
@mcp.resource("agent://capabilities")
async def get_agent_capabilities() -> str:
    """Capacidades del agente de investigación"""
    capabilities = {
        "agent_type": "research_agent",
        "description": "Agente especializado en investigación web avanzada",
        "capabilities": [
            "Generación inteligente de consultas de búsqueda",
            "Búsqueda web iterativa con Google Search API",
            "Análisis y reflexión sobre resultados",
            "Identificación de brechas de conocimiento",
            "Síntesis final con citas verificadas",
            "Soporte para múltiples modelos de Gemini"
        ],
        "supported_models": [
            "gemini-2.0-flash",
            "gemini-2.5-flash", 
            "gemini-2.5-pro"
        ],
        "parameters": {
            "max_research_loops": {
                "description": "Máximo número de iteraciones",
                "range": "1-5",
                "default": 2
            },
            "initial_queries": {
                "description": "Número de consultas iniciales",
                "range": "1-10", 
                "default": 3
            },
            "model": {
                "description": "Modelo de Gemini para síntesis",
                "options": ["gemini-2.0-flash", "gemini-2.5-flash", "gemini-2.5-pro"],
                "default": "gemini-2.5-pro"
            }
        },
        "output_format": {
            "success": "boolean",
            "query": "string",
            "answer": "string with citations",
            "sources": "array of source objects",
            "metadata": "execution statistics"
        }
    }
    
    return json.dumps(capabilities, indent=2)

@mcp.resource("agent://examples")
async def get_usage_examples() -> str:
    """Ejemplos de uso del agente"""
    examples = {
        "basic_research": {
            "description": "Investigación básica sobre un tema",
            "call": {
                "tool": "research_agent",
                "parameters": {
                    "query": "What are the latest developments in artificial intelligence?"
                }
            },
            "expected_output": "Comprehensive answer with current AI developments and citations"
        },
        "quick_research": {
            "description": "Investigación rápida para respuestas inmediatas",
            "call": {
                "tool": "quick_research", 
                "parameters": {
                    "query": "What is quantum computing?"
                }
            },
            "expected_output": "Quick overview with basic information and sources"
        },
        "deep_research": {
            "description": "Investigación profunda para análisis detallado",
            "call": {
                "tool": "deep_research",
                "parameters": {
                    "query": "Impact of climate change on global economy"
                }
            },
            "expected_output": "Detailed analysis with multiple perspectives and extensive sources"
        },
        "custom_parameters": {
            "description": "Investigación con parámetros personalizados",
            "call": {
                "tool": "research_agent",
                "parameters": {
                    "query": "Future of renewable energy",
                    "max_research_loops": 3,
                    "initial_queries": 4,
                    "model": "gemini-2.5-pro"
                }
            },
            "expected_output": "Thorough research with 3 iterations and 4 initial queries"
        }
    }
    
    return json.dumps(examples, indent=2)

# Prompts para guiar el uso del agente
@mcp.prompt
async def research_prompt(topic: str, context: str = "") -> str:
    """Genera un prompt optimizado para investigación"""
    base_prompt = f"Research the following topic comprehensively: {topic}"
    
    if context:
        base_prompt += f"\n\nAdditional context: {context}"
    
    base_prompt += """

Please provide:
1. A comprehensive overview of the topic
2. Current developments and trends
3. Key statistics and data points
4. Expert opinions and perspectives
5. Future implications and predictions
6. Reliable sources and citations

Focus on accuracy, recency, and credibility of information."""
    
    return base_prompt

@mcp.prompt
async def comparative_research_prompt(topic1: str, topic2: str) -> str:
    """Genera un prompt para investigación comparativa"""
    return f"""Compare and contrast the following topics:

Topic A: {topic1}
Topic B: {topic2}

Please provide:
1. Detailed analysis of each topic
2. Key similarities and differences
3. Advantages and disadvantages of each
4. Current market position or relevance
5. Future outlook for both
6. Expert opinions and data to support comparisons
7. Reliable sources and citations

Focus on objective analysis with supporting evidence."""

if __name__ == "__main__":
    # Configurar transporte según variables de entorno
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    
    if transport == "http":
        host = os.getenv("MCP_HOST", "0.0.0.0")
        port = int(os.getenv("MCP_PORT", "8000"))
        mcp.run(transport="http", host=host, port=port)
    else:
        mcp.run(transport="stdio")
```

## 🔧 CONFIGURACIÓN DOCKER ADAPTADA

### 📦 DOCKERFILE OPTIMIZADO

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
ENV PYTHONPATH="/app/src:$PYTHONPATH"

# Copiar archivos de configuración
COPY pyproject.toml uv.lock ./

# Instalar dependencias
RUN uv sync --frozen --no-install-project --no-dev

# Copiar código fuente (incluyendo el backend original)
COPY backend/src/agent/ ./src/research/
COPY src/ ./src/

# Instalar el proyecto
RUN uv sync --frozen --no-dev

# Crear usuario no-root
RUN useradd -m -u 1000 mcpuser && chown -R mcpuser:mcpuser /app
USER mcpuser

# Configurar variables de entorno
ENV PATH="/app/.venv/bin:$PATH"

# Exponer puerto (solo para transporte HTTP)
EXPOSE 8000

# Comando por defecto
ENTRYPOINT ["uv", "run"]
CMD ["src/mcp_server.py"]
```

### 🐙 DOCKER-COMPOSE SIMPLIFICADO

```yaml
# docker-compose.yml
version: '3.8'

services:
  # Agente de investigación como herramienta MCP
  research-agent-mcp:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: research-agent-mcp
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - MCP_TRANSPORT=stdio
      - LOG_LEVEL=INFO
    volumes:
      - ./logs:/app/logs
    stdin_open: true
    tty: true
    restart: unless-stopped

  # Versión HTTP del agente
  research-agent-http:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: research-agent-http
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
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

volumes:
  logs:

networks:
  default:
    name: research-agent-network
```

## 🧪 EJEMPLOS DE USO

### 🐍 CLIENTE PYTHON

```python
# client_example.py
import asyncio
from fastmcp import Client

async def main():
    # Configuración para servidor STDIO con Docker
    config = {
        "mcpServers": {
            "research_agent": {
                "transport": "stdio",
                "command": "docker",
                "args": [
                    "run", "-i", "--rm",
                    "-e", "GEMINI_API_KEY=your_api_key_here",
                    "research-agent-mcp:latest"
                ]
            }
        }
    }
    
    async with Client(config) as client:
        print("🤖 Research Agent MCP Client")
        print("=" * 50)
        
        # Listar herramientas disponibles
        tools = await client.list_tools()
        print(f"\n📋 Available tools: {len(tools)}")
        for tool in tools:
            print(f"  • {tool.name}: {tool.description[:100]}...")
        
        # Ejemplo 1: Investigación básica
        print("\n🔍 Example 1: Basic Research")
        print("-" * 30)
        
        result = await client.call_tool("research_agent", {
            "query": "What are the latest developments in quantum computing?",
            "max_research_loops": 2,
            "initial_queries": 3
        })
        
        if result and hasattr(result, 'content'):
            import json
            data = json.loads(result.content)
            
            print(f"Success: {data.get('success')}")
            print(f"Query: {data.get('query')}")
            print(f"Sources found: {data.get('metadata', {}).get('sources_count', 0)}")
            print(f"Research loops: {data.get('metadata', {}).get('research_loops', 0)}")
            print(f"Answer preview: {data.get('answer', '')[:200]}...")
        
        # Ejemplo 2: Investigación rápida
        print("\n⚡ Example 2: Quick Research")
        print("-" * 30)
        
        result = await client.call_tool("quick_research", {
            "query": "What is machine learning?"
        })
        
        if result and hasattr(result, 'content'):
            data = json.loads(result.content)
            print(f"Quick research completed: {data.get('success')}")
            print(f"Sources: {data.get('metadata', {}).get('sources_count', 0)}")
        
        # Ejemplo 3: Investigación profunda
        print("\n🔬 Example 3: Deep Research")
        print("-" * 30)
        
        result = await client.call_tool("deep_research", {
            "query": "Impact of artificial intelligence on healthcare"
        })
        
        if result and hasattr(result, 'content'):
            data = json.loads(result.content)
            print(f"Deep research completed: {data.get('success')}")
            print(f"Sources: {data.get('metadata', {}).get('sources_count', 0)}")
            print(f"Loops executed: {data.get('metadata', {}).get('research_loops', 0)}")

if __name__ == "__main__":
    asyncio.run(main())
```

### 🤖 AGENTE QUE USA OTRO AGENTE

```python
# agent_using_research_agent.py
import asyncio
from fastmcp import FastMCP, Client

# Crear un agente que usa el agente de investigación
analysis_agent = FastMCP("Analysis Agent")

@analysis_agent.tool
async def analyze_topic_with_research(
    topic: str,
    analysis_type: str = "comprehensive"
) -> dict:
    """
    Analiza un tema usando el agente de investigación y luego aplica análisis adicional.
    
    Args:
        topic: Tema a analizar
        analysis_type: Tipo de análisis (comprehensive, competitive, trend)
    """
    
    # Configuración del cliente para conectar al agente de investigación
    research_config = {
        "mcpServers": {
            "research_agent": {
                "transport": "stdio",
                "command": "docker",
                "args": [
                    "run", "-i", "--rm",
                    "-e", "GEMINI_API_KEY=your_api_key_here",
                    "research-agent-mcp:latest"
                ]
            }
        }
    }
    
    try:
        # Conectar al agente de investigación
        async with Client(research_config) as research_client:
            
            # Paso 1: Realizar investigación usando el otro agente
            if analysis_type == "comprehensive":
                research_result = await research_client.call_tool("deep_research", {
                    "query": topic
                })
            elif analysis_type == "competitive":
                research_result = await research_client.call_tool("research_agent", {
                    "query": f"Competitive analysis of {topic}",
                    "max_research_loops": 3,
                    "initial_queries": 5
                })
            else:  # trend
                research_result = await research_client.call_tool("research_agent", {
                    "query": f"Current trends and future outlook for {topic}",
                    "max_research_loops": 2,
                    "initial_queries": 4
                })
            
            # Extraer datos de la investigación
            import json
            research_data = json.loads(research_result.content)
            
            if not research_data.get('success'):
                return {
                    "success": False,
                    "error": "Research phase failed",
                    "research_error": research_data.get('error')
                }
            
            # Paso 2: Aplicar análisis adicional sobre los resultados
            analysis_result = {
                "success": True,
                "topic": topic,
                "analysis_type": analysis_type,
                "research_summary": research_data.get('answer'),
                "sources_analyzed": len(research_data.get('sources', [])),
                "key_insights": extract_key_insights(research_data.get('answer', '')),
                "recommendations": generate_recommendations(research_data.get('answer', ''), analysis_type),
                "confidence_score": calculate_confidence(research_data.get('metadata', {})),
                "raw_research": research_data
            }
            
            return analysis_result
            
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "topic": topic,
            "analysis_type": analysis_type
        }

def extract_key_insights(text: str) -> list:
    """Extrae insights clave del texto de investigación"""
    # Aquí podrías usar otro LLM o lógica de procesamiento
    # Por simplicidad, retornamos insights simulados
    return [
        "Market growth trends identified",
        "Key technological developments noted", 
        "Competitive landscape analyzed",
        "Future opportunities highlighted"
    ]

def generate_recommendations(text: str, analysis_type: str) -> list:
    """Genera recomendaciones basadas en el análisis"""
    base_recommendations = [
        "Continue monitoring market developments",
        "Evaluate competitive positioning",
        "Consider strategic partnerships"
    ]
    
    if analysis_type == "competitive":
        base_recommendations.extend([
            "Analyze competitor strategies",
            "Identify differentiation opportunities"
        ])
    elif analysis_type == "trend":
        base_recommendations.extend([
            "Prepare for emerging trends",
            "Invest in future technologies"
        ])
    
    return base_recommendations

def calculate_confidence(metadata: dict) -> float:
    """Calcula un score de confianza basado en los metadatos"""
    sources_count = metadata.get('sources_count', 0)
    research_loops = metadata.get('research_loops', 0)
    
    # Score simple basado en cantidad de fuentes y loops
    base_score = min(sources_count * 5, 50)  # Max 50 por fuentes
    loop_bonus = research_loops * 10  # 10 puntos por loop
    
    return min(base_score + loop_bonus, 100) / 100  # Normalizar a 0-1

if __name__ == "__main__":
    # Ejecutar el agente de análisis
    analysis_agent.run()
```

## 📋 CONFIGURACIÓN DE CLIENTES

### 🖥️ CLAUDE DESKTOP

```json
// ~/.config/claude-desktop/claude_desktop_config.json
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

### 🔧 LM STUDIO

```json
{
  "name": "Research Agent",
  "description": "Complete research agent with web search and analysis",
  "transport": {
    "type": "stdio",
    "command": "docker",
    "args": [
      "run", "-i", "--rm",
      "-e", "GEMINI_API_KEY=your_api_key_here", 
      "research-agent-mcp:latest"
    ]
  }
}
```

## 🚀 COMANDOS DE DEPLOYMENT

```bash
# 1. Clonar tu proyecto actual
cp -r backend/src/agent src/research

# 2. Crear el servidor MCP
# (Usar el código de mcp_server.py de arriba)

# 3. Build Docker image
docker build -t research-agent-mcp .

# 4. Ejecutar con STDIO (para Claude Desktop)
docker run -it --rm \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  research-agent-mcp

# 5. Ejecutar con HTTP (para clientes web)
docker run -d \
  -p 8000:8000 \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  -e MCP_TRANSPORT=http \
  --name research-agent \
  research-agent-mcp

# 6. Test rápido
docker run -it --rm \
  -e GEMINI_API_KEY=$GEMINI_API_KEY \
  research-agent-mcp \
  python -c "
from src.mcp_server import mcp
print('✅ Research Agent MCP Server ready!')
print(f'Tools available: {len(mcp._tools)}')
"
```

## 🎯 VENTAJAS DE ESTE ENFOQUE

### ✅ **Para el Cliente/Agente que Llama:**
- **Una sola llamada** ejecuta todo el flujo
- **No necesita conocer** los pasos internos
- **Resultado completo** con respuesta y fuentes
- **Interfaz simple** y predecible

### ✅ **Para el Agente de Investigación:**
- **Encapsulación completa** del grafo
- **Reutilización total** del código existente
- **Flexibilidad** en parámetros de configuración
- **Mantenimiento centralizado**

### ✅ **Para Arquitecturas Multi-Agente:**
- **Composabilidad** fácil de agentes
- **Especialización** clara de responsabilidades
- **Escalabilidad** horizontal
- **Interoperabilidad** estándar MCP

¿Te parece bien este enfoque? ¿Quieres que implemente alguna parte específica o tienes alguna modificación en mente?