#!/usr/bin/env python3
"""
Ejemplo de cliente para el Research Agent MCP Server

Este script demuestra cómo conectarse y usar el servidor MCP
de investigación desde un cliente Python.
"""

import asyncio
import json
import os
from typing import Dict, Any

# Nota: fastmcp debe estar instalado para usar este cliente
# pip install fastmcp

try:
    from fastmcp import Client
except ImportError:
    print("❌ FastMCP no está instalado. Instálalo con: pip install fastmcp")
    exit(1)


class ResearchClient:
    """Cliente para el Research Agent MCP Server"""
    
    def __init__(self, server_config: Dict[str, Any]):
        self.config = {"mcpServers": {"research": server_config}}
    
    async def connect(self):
        """Conectar al servidor MCP"""
        self.client = Client(self.config)
        await self.client.__aenter__()
        return self
    
    async def disconnect(self):
        """Desconectar del servidor MCP"""
        if hasattr(self, 'client'):
            await self.client.__aexit__(None, None, None)
    
    async def list_capabilities(self):
        """Listar capacidades del servidor"""
        try:
            tools = await self.client.list_tools()
            resources = await self.client.list_resources()
            prompts = await self.client.list_prompts()
            
            print("🛠️ Herramientas disponibles:")
            for tool in tools:
                print(f"  • {tool.name}: {tool.description[:100]}...")
            
            print(f"\n📚 Recursos disponibles:")
            for resource in resources:
                print(f"  • {resource.uri}")
            
            print(f"\n🎨 Prompts disponibles:")
            for prompt in prompts:
                print(f"  • {prompt.name}: {prompt.description[:100]}...")
                
        except Exception as e:
            print(f"❌ Error listando capacidades: {e}")
    
    async def research(self, query: str, mode: str = "standard") -> Dict[str, Any]:
        """Realizar investigación"""
        try:
            if mode == "quick":
                result = await self.client.call_tool("quick_research", {"query": query})
            elif mode == "deep":
                result = await self.client.call_tool("deep_research", {"query": query})
            else:  # standard
                result = await self.client.call_tool("research_agent", {"query": query})
            
            return json.loads(result.content) if hasattr(result, 'content') else result
            
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def get_agent_info(self):
        """Obtener información del agente"""
        try:
            capabilities = await self.client.read_resource("agent://capabilities")
            examples = await self.client.read_resource("agent://examples")
            config = await self.client.read_resource("config://system")
            
            return {
                "capabilities": json.loads(capabilities.content),
                "examples": json.loads(examples.content),
                "config": json.loads(config.content)
            }
        except Exception as e:
            print(f"❌ Error obteniendo información: {e}")
            return None


async def demo_stdio_client():
    """Demo con cliente STDIO (Docker)"""
    print("🐳 Conectando al servidor MCP via Docker (STDIO)...")
    
    server_config = {
        "transport": "stdio",
        "command": "docker",
        "args": [
            "run", "-i", "--rm",
            "-e", f"GEMINI_API_KEY={os.getenv('GEMINI_API_KEY', 'your_api_key')}",
            "research-agent-mcp:latest"
        ]
    }
    
    client = ResearchClient(server_config)
    
    try:
        await client.connect()
        print("✅ Conectado al servidor MCP")
        
        # Listar capacidades
        await client.list_capabilities()
        
        # Ejemplo de investigación rápida
        print("\n⚡ Ejemplo: Investigación rápida")
        result = await client.research("What is artificial intelligence?", mode="quick")
        if result.get("success"):
            print(f"✅ Investigación completada en {result['metadata']['research_loops']} loops")
            print(f"📊 Fuentes encontradas: {result['metadata']['sources_count']}")
            print(f"📝 Respuesta: {result['answer'][:200]}...")
        else:
            print(f"❌ Error: {result.get('error')}")
        
        # Ejemplo de investigación estándar
        print("\n🔍 Ejemplo: Investigación estándar")
        result = await client.research("Latest developments in quantum computing 2024")
        if result.get("success"):
            print(f"✅ Investigación completada")
            print(f"📊 Estadísticas:")
            print(f"  - Loops ejecutados: {result['metadata']['research_loops']}")
            print(f"  - Consultas totales: {result['metadata']['total_queries']}")
            print(f"  - Fuentes encontradas: {result['metadata']['sources_count']}")
            print(f"  - Modelo usado: {result['metadata']['model_used']}")
        else:
            print(f"❌ Error: {result.get('error')}")
        
    except Exception as e:
        print(f"❌ Error en demo: {e}")
    finally:
        await client.disconnect()


async def demo_http_client():
    """Demo con cliente HTTP"""
    print("🌐 Conectando al servidor MCP via HTTP...")
    
    server_config = {
        "url": "http://localhost:8000/mcp"
    }
    
    client = ResearchClient(server_config)
    
    try:
        await client.connect()
        print("✅ Conectado al servidor MCP")
        
        # Obtener información del agente
        print("\n📋 Información del agente:")
        info = await client.get_agent_info()
        if info:
            print(f"  - Tipo: {info['capabilities']['agent_type']}")
            print(f"  - Versión: {info['capabilities']['version']}")
            print(f"  - Modelos soportados: {len(info['capabilities']['supported_models'])}")
            print(f"  - Transporte: {info['config']['server_info']['transport']}")
        
        # Ejemplo de investigación profunda
        print("\n🔬 Ejemplo: Investigación profunda")
        result = await client.research(
            "Compare renewable energy technologies: solar vs wind vs hydroelectric",
            mode="deep"
        )
        
        if result.get("success"):
            print(f"✅ Investigación profunda completada")
            print(f"📊 Estadísticas detalladas:")
            for key, value in result['metadata'].items():
                print(f"  - {key}: {value}")
            
            print(f"\n📚 Fuentes utilizadas:")
            for i, source in enumerate(result['sources'][:3], 1):
                print(f"  {i}. {source.get('label', 'Unknown')}: {source.get('value', 'No URL')}")
            
            if len(result['sources']) > 3:
                print(f"  ... y {len(result['sources']) - 3} fuentes más")
        else:
            print(f"❌ Error: {result.get('error')}")
        
    except Exception as e:
        print(f"❌ Error en demo: {e}")
    finally:
        await client.disconnect()


async def interactive_mode():
    """Modo interactivo"""
    print("🎮 Modo interactivo - Research Agent MCP Client")
    print("Comandos disponibles:")
    print("  - research <query>: Investigación estándar")
    print("  - quick <query>: Investigación rápida")
    print("  - deep <query>: Investigación profunda")
    print("  - info: Información del agente")
    print("  - quit: Salir")
    
    # Configurar cliente (HTTP por defecto)
    server_config = {
        "url": "http://localhost:8000/mcp"
    }
    
    client = ResearchClient(server_config)
    
    try:
        await client.connect()
        print("✅ Conectado al servidor MCP")
        
        while True:
            try:
                command = input("\n> ").strip()
                
                if command.lower() in ['quit', 'exit', 'q']:
                    break
                
                if command.lower() == 'info':
                    info = await client.get_agent_info()
                    if info:
                        print(json.dumps(info['capabilities'], indent=2))
                    continue
                
                parts = command.split(' ', 1)
                if len(parts) < 2:
                    print("❌ Formato: <comando> <query>")
                    continue
                
                cmd, query = parts
                
                if cmd.lower() in ['research', 'quick', 'deep']:
                    mode = "standard" if cmd.lower() == "research" else cmd.lower()
                    print(f"🔍 Investigando: {query}")
                    
                    result = await client.research(query, mode=mode)
                    
                    if result.get("success"):
                        print(f"✅ Completado en {result['metadata']['research_loops']} loops")
                        print(f"📊 {result['metadata']['sources_count']} fuentes")
                        print(f"📝 Respuesta:\n{result['answer']}")
                    else:
                        print(f"❌ Error: {result.get('error')}")
                else:
                    print("❌ Comando no reconocido")
                    
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")
        
    except Exception as e:
        print(f"❌ Error conectando: {e}")
    finally:
        await client.disconnect()
        print("👋 Desconectado")


async def main():
    """Función principal"""
    print("🔍 Research Agent MCP Client")
    print("=" * 50)
    
    # Verificar variables de entorno
    if not os.getenv("GEMINI_API_KEY"):
        print("⚠️ GEMINI_API_KEY no está configurado")
        print("Configúralo con: export GEMINI_API_KEY=your_api_key")
    
    # Menú de opciones
    print("\nSelecciona el modo de demo:")
    print("1. Demo con Docker (STDIO)")
    print("2. Demo con HTTP")
    print("3. Modo interactivo")
    print("4. Salir")
    
    try:
        choice = input("\nOpción (1-4): ").strip()
        
        if choice == "1":
            await demo_stdio_client()
        elif choice == "2":
            await demo_http_client()
        elif choice == "3":
            await interactive_mode()
        elif choice == "4":
            print("👋 ¡Hasta luego!")
        else:
            print("❌ Opción no válida")
            
    except KeyboardInterrupt:
        print("\n👋 ¡Hasta luego!")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    asyncio.run(main())