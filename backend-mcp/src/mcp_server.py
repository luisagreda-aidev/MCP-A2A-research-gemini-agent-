#!/usr/bin/env python3
"""
Research Agent MCP Server

Servidor MCP que expone un agente de investigación completo usando FastMCP.
El agente ejecuta un flujo completo de investigación web que incluye:
- Generación inteligente de consultas de búsqueda
- Búsqueda web iterativa con Google Search
- Análisis y reflexión sobre resultados
- Síntesis final con citas verificadas
"""

import os
import json
import asyncio
from typing import Dict, Any, Optional
from datetime import datetime

from fastmcp import FastMCP, Context
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv

# Importar el grafo de investigación original
from research.graph import graph
from research.configuration import Configuration

# Cargar variables de entorno
load_dotenv()

# Verificar API key
if os.getenv("GEMINI_API_KEY") is None:
    raise ValueError("GEMINI_API_KEY is not set. Please set it in your .env file.")

# Crear servidor MCP
mcp = FastMCP(
    name=os.getenv("MCP_SERVER_NAME", "Research Agent MCP Server"),
    instructions="""
    Servidor MCP que expone un agente de investigación completo.
    
    El agente ejecuta un flujo completo de investigación web que incluye:
    - Generación inteligente de consultas de búsqueda
    - Búsqueda web iterativa con Google Search API
    - Análisis y reflexión sobre resultados
    - Síntesis final con citas verificadas
    
    Herramientas principales:
    - research_agent: Ejecuta investigación completa sobre cualquier tema
    - quick_research: Investigación rápida (1 loop, 2 queries)
    - deep_research: Investigación profunda (3 loops, 5 queries)
    
    Recursos disponibles:
    - agent://capabilities: Capacidades del agente
    - agent://examples: Ejemplos de uso
    - config://system: Configuración del sistema
    
    Prompts disponibles:
    - research_prompt: Genera prompts optimizados para investigación
    - comparative_research_prompt: Genera prompts para investigación comparativa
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
        
        # Validar parámetros
        max_research_loops = max(1, min(max_research_loops, 5))
        initial_queries = max(1, min(initial_queries, 10))
        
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
                "max_loops_configured": max_research_loops,
                "execution_time": datetime.utcnow().isoformat(),
                "graph_name": "research-agent-mcp"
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
                "max_loops_configured": max_research_loops,
                "execution_time": datetime.utcnow().isoformat()
            }
        }
        
        # Log error
        if ctx:
            await ctx.error(f"❌ Research failed: {str(e)}")
        
        return error_result


@mcp.tool
async def quick_research(
    query: str,
    ctx: Context = None
) -> dict:
    """
    Investigación rápida con configuración optimizada para velocidad.
    
    Configuración:
    - 1 loop de investigación
    - 2 consultas iniciales
    - Modelo gemini-2.0-flash (más rápido)
    
    Args:
        query: Pregunta o tema a investigar
        
    Returns:
        dict: Resultado de investigación rápida
    """
    if ctx:
        await ctx.info(f"⚡ Quick research mode for: {query}")
    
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
    
    Configuración:
    - 3 loops de investigación
    - 5 consultas iniciales
    - Modelo gemini-2.5-pro (más preciso)
    
    Args:
        query: Pregunta o tema a investigar
        
    Returns:
        dict: Resultado de investigación profunda
    """
    if ctx:
        await ctx.info(f"🔬 Deep research mode for: {query}")
    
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
        "version": "1.0.0",
        "capabilities": [
            "Generación inteligente de consultas de búsqueda",
            "Búsqueda web iterativa con Google Search API",
            "Análisis y reflexión sobre resultados",
            "Identificación de brechas de conocimiento",
            "Síntesis final con citas verificadas",
            "Soporte para múltiples modelos de Gemini",
            "Configuración flexible de parámetros",
            "Logging detallado de ejecución"
        ],
        "supported_models": [
            {
                "name": "gemini-2.0-flash",
                "description": "Modelo rápido para generación de consultas",
                "use_case": "Query generation, quick research",
                "speed": "fast",
                "cost": "low"
            },
            {
                "name": "gemini-2.5-flash",
                "description": "Modelo balanceado para reflexión",
                "use_case": "Analysis and reflection",
                "speed": "medium",
                "cost": "medium"
            },
            {
                "name": "gemini-2.5-pro",
                "description": "Modelo avanzado para síntesis final",
                "use_case": "Final answer synthesis, deep research",
                "speed": "slower",
                "cost": "high"
            }
        ],
        "parameters": {
            "max_research_loops": {
                "description": "Máximo número de iteraciones",
                "range": "1-5",
                "default": 2,
                "impact": "Más loops = más profundidad pero más tiempo"
            },
            "initial_queries": {
                "description": "Número de consultas iniciales",
                "range": "1-10", 
                "default": 3,
                "impact": "Más queries = más cobertura pero más costo"
            },
            "model": {
                "description": "Modelo de Gemini para síntesis",
                "options": ["gemini-2.0-flash", "gemini-2.5-flash", "gemini-2.5-pro"],
                "default": "gemini-2.5-pro",
                "impact": "Modelos más avanzados = mejor calidad pero más costo"
            }
        },
        "output_format": {
            "success": "boolean - Indica si la investigación fue exitosa",
            "query": "string - Consulta original del usuario",
            "answer": "string - Respuesta final con citas en formato markdown",
            "sources": "array - Lista de fuentes utilizadas con URLs y títulos",
            "search_queries": "array - Consultas de búsqueda generadas",
            "web_research_results": "array - Resultados de cada búsqueda web",
            "metadata": "object - Estadísticas de ejecución y configuración"
        },
        "performance": {
            "quick_research": "~30-60 segundos",
            "standard_research": "~60-120 segundos",
            "deep_research": "~120-300 segundos"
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
            "expected_output": "Comprehensive answer with current AI developments and citations",
            "use_case": "General research, news updates, trend analysis"
        },
        "quick_research": {
            "description": "Investigación rápida para respuestas inmediatas",
            "call": {
                "tool": "quick_research", 
                "parameters": {
                    "query": "What is quantum computing?"
                }
            },
            "expected_output": "Quick overview with basic information and sources",
            "use_case": "Quick facts, definitions, basic overviews"
        },
        "deep_research": {
            "description": "Investigación profunda para análisis detallado",
            "call": {
                "tool": "deep_research",
                "parameters": {
                    "query": "Impact of climate change on global economy"
                }
            },
            "expected_output": "Detailed analysis with multiple perspectives and extensive sources",
            "use_case": "Academic research, detailed analysis, comprehensive reports"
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
            "expected_output": "Thorough research with 3 iterations and 4 initial queries",
            "use_case": "Custom research depth, specific requirements"
        },
        "technical_research": {
            "description": "Investigación técnica especializada",
            "call": {
                "tool": "research_agent",
                "parameters": {
                    "query": "Latest advances in neural network architectures 2024",
                    "max_research_loops": 2,
                    "initial_queries": 5,
                    "model": "gemini-2.5-pro"
                }
            },
            "expected_output": "Technical analysis with recent papers and developments",
            "use_case": "Technical research, academic papers, cutting-edge developments"
        },
        "comparative_analysis": {
            "description": "Análisis comparativo entre opciones",
            "call": {
                "tool": "research_agent",
                "parameters": {
                    "query": "Compare Python vs JavaScript for web development in 2024"
                }
            },
            "expected_output": "Detailed comparison with pros, cons, and current trends",
            "use_case": "Decision making, technology comparison, evaluation"
        }
    }
    
    return json.dumps(examples, indent=2)


@mcp.resource("config://system")
async def get_system_config() -> str:
    """Configuración actual del sistema"""
    config_data = {
        "server_info": {
            "name": os.getenv("MCP_SERVER_NAME", "Research Agent MCP Server"),
            "description": os.getenv("MCP_SERVER_DESCRIPTION", "Servidor MCP especializado en investigación web avanzada"),
            "version": "1.0.0",
            "transport": os.getenv("MCP_TRANSPORT", "stdio"),
            "host": os.getenv("MCP_HOST", "0.0.0.0"),
            "port": int(os.getenv("MCP_PORT", "8000"))
        },
        "models": {
            "query_generator": os.getenv("QUERY_GENERATOR_MODEL", "gemini-2.0-flash"),
            "reflection": os.getenv("REFLECTION_MODEL", "gemini-2.5-flash"),
            "answer": os.getenv("ANSWER_MODEL", "gemini-2.5-pro")
        },
        "parameters": {
            "initial_queries": int(os.getenv("NUMBER_OF_INITIAL_QUERIES", "3")),
            "max_loops": int(os.getenv("MAX_RESEARCH_LOOPS", "2"))
        },
        "logging": {
            "level": os.getenv("LOG_LEVEL", "INFO"),
            "debug": os.getenv("ENABLE_DEBUG", "false").lower() == "true"
        },
        "paths": {
            "logs": os.getenv("LOGS_PATH", "./logs"),
            "data": os.getenv("DATA_PATH", "./data")
        },
        "features": {
            "metrics_enabled": os.getenv("ENABLE_METRICS", "true").lower() == "true",
            "auth_enabled": os.getenv("MCP_AUTH_ENABLED", "false").lower() == "true"
        },
        "api_keys": {
            "gemini_configured": bool(os.getenv("GEMINI_API_KEY")),
            "mcp_auth_configured": bool(os.getenv("MCP_API_KEY"))
        }
    }
    
    return json.dumps(config_data, indent=2)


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


@mcp.prompt
async def technical_research_prompt(topic: str, depth: str = "intermediate") -> str:
    """Genera un prompt para investigación técnica"""
    depth_instructions = {
        "basic": "Focus on fundamental concepts and basic explanations",
        "intermediate": "Include technical details and implementation aspects",
        "advanced": "Provide in-depth technical analysis and cutting-edge developments"
    }
    
    instruction = depth_instructions.get(depth, depth_instructions["intermediate"])
    
    return f"""Conduct technical research on: {topic}

Research depth: {depth}
Instructions: {instruction}

Please provide:
1. Technical overview and core concepts
2. Current state of the technology
3. Recent developments and innovations
4. Implementation considerations
5. Performance metrics and benchmarks
6. Future roadmap and emerging trends
7. Technical sources and documentation

Focus on technical accuracy and current best practices."""


def main():
    """Función principal para ejecutar el servidor MCP"""
    # Configurar transporte según variables de entorno
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    
    print(f"🚀 Starting Research Agent MCP Server...")
    print(f"📡 Transport: {transport}")
    print(f"🔑 Gemini API Key: {'✅ Configured' if os.getenv('GEMINI_API_KEY') else '❌ Missing'}")
    
    if transport == "http":
        host = os.getenv("MCP_HOST", "0.0.0.0")
        port = int(os.getenv("MCP_PORT", "8000"))
        print(f"🌐 HTTP Server: http://{host}:{port}")
        mcp.run(transport="http", host=host, port=port)
    else:
        print(f"📺 STDIO mode - ready for MCP client connection")
        mcp.run(transport="stdio")


if __name__ == "__main__":
    main()