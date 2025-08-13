# 📋 GUÍA SIMPLE: CÓMO AGREGAR MÁS AGENTES Y HERRAMIENTAS

## 🎯 RESUMEN DEL SISTEMA ACTUAL

Tu sistema tiene **1 agente de investigación** que funciona así:
1. **Genera consultas** de búsqueda web
2. **Busca en Google** usando la API nativa de Gemini
3. **Reflexiona** sobre los resultados para ver si necesita más información
4. **Finaliza** con una respuesta completa con citas

## 📁 ESTRUCTURA ACTUAL DE ARCHIVOS

```
backend/src/agent/
├── graph.py           # ⭐ GRAFO PRINCIPAL - Define el flujo del agente
├── prompts.py         # ⭐ PROMPTS - Instrucciones para cada paso
├── configuration.py   # ⭐ CONFIGURACIÓN - Modelos y parámetros
├── tools_and_schemas.py # Esquemas de datos
├── state.py          # Estados del grafo
├── utils.py          # Utilidades
└── app.py            # API FastAPI
```

## ⚙️ CONFIGURACIÓN ACTUAL

### 🤖 MODELOS CONFIGURADOS
**Archivo:** `backend/src/agent/configuration.py`

```python
class Configuration(BaseModel):
    # Modelo para generar consultas de búsqueda
    query_generator_model: str = \"gemini-2.0-flash\"
    
    # Modelo para reflexionar sobre resultados
    reflection_model: str = \"gemini-2.5-flash\"
    
    # Modelo para generar respuesta final
    answer_model: str = \"gemini-2.5-pro\"
    
    # Número de consultas iniciales
    number_of_initial_queries: int = 3
    
    # Máximo de loops de investigación
    max_research_loops: int = 2
```

### 🌡️ TEMPERATURAS ACTUALES
**Archivo:** `backend/src/agent/graph.py`

```python
# Generación de consultas (línea ~60)
llm = ChatGoogleGenerativeAI(
    model=configurable.query_generator_model,
    temperature=1.0,  # ⭐ ALTA CREATIVIDAD para consultas diversas
    max_retries=2,
)

# Búsqueda web (línea ~100)
response = genai_client.models.generate_content(
    config={
        \"temperature\": 0,  # ⭐ BAJA para resultados consistentes
    },
)

# Reflexión (línea ~140)
llm = ChatGoogleGenerativeAI(
    model=reasoning_model,
    temperature=1.0,  # ⭐ ALTA para análisis creativo
    max_retries=2,
)

# Respuesta final (línea ~200)
llm = ChatGoogleGenerativeAI(
    model=reasoning_model,
    temperature=0,  # ⭐ BAJA para respuestas precisas
    max_retries=2,
)
```

## 🛠️ HERRAMIENTAS ACTUALES

### 🔍 HERRAMIENTA PRINCIPAL: Google Search
**Ubicación:** `backend/src/agent/graph.py` línea ~100

```python
# La única herramienta actual
config={
    \"tools\": [{\"google_search\": {}}],  # ⭐ GOOGLE SEARCH NATIVO
    \"temperature\": 0,
}
```

**Capacidades:**
- ✅ Búsqueda web en tiempo real
- ✅ Acceso a información actualizada
- ✅ Metadatos de grounding (citas automáticas)
- ✅ Múltiples resultados por consulta

## 📝 PROMPTS ACTUALES

### 🔍 1. GENERACIÓN DE CONSULTAS
**Archivo:** `backend/src/agent/prompts.py`

```python
query_writer_instructions = \"\"\"
Tu objetivo es generar consultas de búsqueda web sofisticadas y diversas.

Instrucciones:
- Prefiere una sola consulta, solo agrega otra si la pregunta original requiere múltiples aspectos
- Cada consulta debe enfocarse en un aspecto específico
- No produzcas más de {number_queries} consultas
- Las consultas deben ser diversas
- Asegúrate de que se recopile la información más actual. La fecha actual es {current_date}
\"\"\"
```

### 🌐 2. BÚSQUEDA WEB
```python
web_searcher_instructions = \"\"\"
Realiza búsquedas dirigidas en Google para recopilar información reciente y creíble sobre \"{research_topic}\"

Instrucciones:
- Asegúrate de que se recopile la información más actual. La fecha actual es {current_date}
- Realiza múltiples búsquedas diversas para recopilar información completa
- Consolida hallazgos clave mientras rastreas meticulosamente las fuentes
- Solo incluye información encontrada en los resultados de búsqueda
\"\"\"
```

### 🤔 3. REFLEXIÓN
```python
reflection_instructions = \"\"\"
Eres un asistente de investigación experto analizando resúmenes sobre \"{research_topic}\".

Instrucciones:
- Identifica brechas de conocimiento o áreas que necesitan exploración más profunda
- Si los resúmenes proporcionados son suficientes, no generes una consulta de seguimiento
- Si hay una brecha de conocimiento, genera una consulta de seguimiento
- Enfócate en detalles técnicos, especificaciones de implementación o tendencias emergentes
\"\"\"
```

### ✅ 4. RESPUESTA FINAL
```python
answer_instructions = \"\"\"
Genera una respuesta de alta calidad a la pregunta del usuario basada en los resúmenes proporcionados.

Instrucciones:
- La fecha actual es {current_date}
- Tienes acceso a toda la información recopilada de los pasos anteriores
- Genera una respuesta de alta calidad basada en los resúmenes y la pregunta del usuario
- Incluye las fuentes que usaste en formato markdown (ej. [apnews](https://ejemplo.com))
\"\"\"
```

## 🚀 CÓMO AGREGAR MÁS AGENTES

### 📋 OPCIÓN 1: AGENTE SIMPLE (RECOMENDADO)

**1. Crear nuevo archivo de agente:**
```bash
# Crear archivo para nuevo agente
touch backend/src/agent/code_agent.py
```

**2. Estructura básica del nuevo agente:**
```python
# backend/src/agent/code_agent.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage
from .configuration import Configuration

def code_analysis_agent(user_input: str, config: dict = None) -> dict:
    \"\"\"Agente especializado en análisis de código\"\"\"
    
    # Configuración
    configuration = Configuration.from_runnable_config(config)
    
    # Prompt especializado
    prompt = f\"\"\"
    Eres un experto en análisis de código. Analiza el siguiente código y proporciona:
    1. Resumen de funcionalidad
    2. Posibles mejoras
    3. Problemas de seguridad
    4. Optimizaciones de rendimiento
    
    Código a analizar:
    {user_input}
    \"\"\"
    
    # Modelo
    llm = ChatGoogleGenerativeAI(
        model=\"gemini-2.5-pro\",
        temperature=0.3,  # Creatividad moderada
        api_key=os.getenv(\"GEMINI_API_KEY\"),
    )
    
    # Ejecutar
    result = llm.invoke(prompt)
    
    return {
        \"agent_type\": \"code_analysis\",
        \"analysis\": result.content,
        \"model_used\": \"gemini-2.5-pro\"
    }
```

**3. Agregar endpoint en app.py:**
```python
# backend/src/agent/app.py - Agregar esta función
from .code_agent import code_analysis_agent

@app.post(\"/api/code-analysis\")
async def analyze_code(request: dict):
    \"\"\"Endpoint para análisis de código\"\"\"
    code = request.get(\"code\", \"\")
    config = request.get(\"config\", {})
    
    result = code_analysis_agent(code, config)
    return result
```

### 📋 OPCIÓN 2: AGENTE CON GRAFO COMPLETO

**1. Crear archivo de agente complejo:**
```python
# backend/src/agent/documentation_agent.py
from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from typing import TypedDict
import os

class DocState(TypedDict):
    input_text: str
    analysis: str
    documentation: str
    final_result: str

def analyze_content(state: DocState) -> DocState:
    \"\"\"Analiza el contenido para documentar\"\"\"
    llm = ChatGoogleGenerativeAI(
        model=\"gemini-2.5-flash\",
        temperature=0.2,
        api_key=os.getenv(\"GEMINI_API_KEY\"),
    )
    
    prompt = f\"\"\"
    Analiza el siguiente contenido y identifica:
    1. Componentes principales
    2. Funcionalidades clave
    3. Dependencias
    4. Casos de uso
    
    Contenido: {state['input_text']}
    \"\"\"
    
    result = llm.invoke(prompt)
    return {**state, \"analysis\": result.content}

def generate_documentation(state: DocState) -> DocState:
    \"\"\"Genera documentación basada en el análisis\"\"\"
    llm = ChatGoogleGenerativeAI(
        model=\"gemini-2.5-pro\",
        temperature=0.1,
        api_key=os.getenv(\"GEMINI_API_KEY\"),
    )
    
    prompt = f\"\"\"
    Basado en este análisis, genera documentación completa en formato Markdown:
    
    Análisis: {state['analysis']}
    
    Incluye:
    - Descripción general
    - Instalación/configuración
    - Ejemplos de uso
    - API reference si aplica
    \"\"\"
    
    result = llm.invoke(prompt)
    return {**state, \"documentation\": result.content}

def finalize_docs(state: DocState) -> DocState:
    \"\"\"Finaliza y formatea la documentación\"\"\"
    final_result = f\"\"\"
# Documentación Generada

## Análisis
{state['analysis']}

## Documentación
{state['documentation']}
\"\"\"
    return {**state, \"final_result\": final_result}

# Crear el grafo
def create_documentation_graph():
    builder = StateGraph(DocState)
    
    # Agregar nodos
    builder.add_node(\"analyze\", analyze_content)
    builder.add_node(\"document\", generate_documentation)
    builder.add_node(\"finalize\", finalize_docs)
    
    # Definir flujo
    builder.add_edge(START, \"analyze\")
    builder.add_edge(\"analyze\", \"document\")
    builder.add_edge(\"document\", \"finalize\")
    builder.add_edge(\"finalize\", END)
    
    return builder.compile()

# Función principal
def documentation_agent(input_text: str) -> dict:
    graph = create_documentation_graph()
    result = graph.invoke({\"input_text\": input_text})
    return result
```

## 🔧 CÓMO AGREGAR MÁS HERRAMIENTAS

### 🛠️ OPCIÓN 1: HERRAMIENTAS SIMPLES

**1. Crear archivo de herramientas:**
```python
# backend/src/agent/custom_tools.py
import requests
import subprocess
import json

def file_analyzer_tool(file_path: str) -> dict:
    \"\"\"Analiza archivos del sistema\"\"\"
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            \"file_path\": file_path,
            \"size\": len(content),
            \"lines\": len(content.split('\\n')),
            \"content_preview\": content[:500] + \"...\" if len(content) > 500 else content
        }
    except Exception as e:
        return {\"error\": str(e)}

def git_info_tool(repo_path: str = \".\") -> dict:
    \"\"\"Obtiene información de Git\"\"\"
    try:
        # Obtener branch actual
        branch = subprocess.check_output(
            [\"git\", \"branch\", \"--show-current\"], 
            cwd=repo_path
        ).decode().strip()
        
        # Obtener último commit
        last_commit = subprocess.check_output(
            [\"git\", \"log\", \"-1\", \"--oneline\"], 
            cwd=repo_path
        ).decode().strip()
        
        return {
            \"current_branch\": branch,
            \"last_commit\": last_commit,
            \"repo_path\": repo_path
        }
    except Exception as e:
        return {\"error\": str(e)}

def api_call_tool(url: str, method: str = \"GET\", headers: dict = None) -> dict:
    \"\"\"Realiza llamadas a APIs\"\"\"
    try:
        response = requests.request(method, url, headers=headers or {})
        return {
            \"status_code\": response.status_code,
            \"data\": response.json() if response.headers.get('content-type', '').startswith('application/json') else response.text,
            \"headers\": dict(response.headers)
        }
    except Exception as e:
        return {\"error\": str(e)}
```

**2. Integrar herramientas en agente:**
```python
# Modificar backend/src/agent/graph.py - Agregar después de la línea 15
from .custom_tools import file_analyzer_tool, git_info_tool, api_call_tool

# Crear nuevo nodo que use herramientas personalizadas
def custom_research(state: WebSearchState, config: RunnableConfig) -> OverallState:
    \"\"\"Investigación usando herramientas personalizadas\"\"\"
    search_query = state[\"search_query\"]
    
    # Usar herramientas según el tipo de consulta
    results = []
    
    if \"file\" in search_query.lower():
        # Si la consulta menciona archivos, usar file_analyzer_tool
        file_result = file_analyzer_tool(\"README.md\")  # Ejemplo
        results.append(f\"Análisis de archivo: {file_result}\")
    
    if \"git\" in search_query.lower():
        # Si menciona git, usar git_info_tool
        git_result = git_info_tool()
        results.append(f\"Información de Git: {git_result}\")
    
    if \"api\" in search_query.lower():
        # Si menciona API, hacer llamada de ejemplo
        api_result = api_call_tool(\"https://api.github.com/repos/microsoft/vscode\")
        results.append(f\"Datos de API: {api_result}\")
    
    # Combinar con búsqueda web normal si es necesario
    if not results:
        # Fallback a búsqueda web normal
        return web_research(state, config)
    
    combined_result = \"\\n\\n\".join(results)
    
    return {
        \"sources_gathered\": [{\"short_url\": \"custom_tools\", \"value\": \"Herramientas personalizadas\"}],
        \"search_query\": [state[\"search_query\"]],
        \"web_research_result\": [combined_result],
    }
```

### 🛠️ OPCIÓN 2: HERRAMIENTAS AVANZADAS CON LANGCHAIN

**1. Instalar herramientas adicionales:**
```bash
# Agregar al pyproject.toml
pip install langchain-community wikipedia-api python-dotenv
```

**2. Crear herramientas avanzadas:**
```python
# backend/src/agent/advanced_tools.py
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.tools import Tool

def create_wikipedia_tool():
    \"\"\"Herramienta de Wikipedia\"\"\"
    wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
    return wikipedia

def create_duckduckgo_tool():
    \"\"\"Herramienta de búsqueda DuckDuckGo\"\"\"
    search = DuckDuckGoSearchRun()
    return search

def create_calculator_tool():
    \"\"\"Calculadora simple\"\"\"
    def calculate(expression: str) -> str:
        try:
            # Solo permitir operaciones seguras
            allowed_chars = set('0123456789+-*/.() ')
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f\"Resultado: {result}\"
            else:
                return \"Error: Expresión no válida\"
        except Exception as e:
            return f\"Error en cálculo: {str(e)}\"
    
    return Tool(
        name=\"calculator\",
        description=\"Realiza cálculos matemáticos simples\",
        func=calculate
    )

# Lista de todas las herramientas disponibles
AVAILABLE_TOOLS = {
    \"wikipedia\": create_wikipedia_tool,
    \"duckduckgo\": create_duckduckgo_tool,
    \"calculator\": create_calculator_tool,
}
```

## 🎛️ CÓMO MODIFICAR PARÁMETROS

### 🌡️ CAMBIAR TEMPERATURAS

**Archivo:** `backend/src/agent/graph.py`

```python
# LÍNEA ~60 - Generación de consultas
llm = ChatGoogleGenerativeAI(
    model=configurable.query_generator_model,
    temperature=0.8,  # ⭐ CAMBIAR: 0.0 = conservador, 1.0 = creativo
    max_retries=2,
)

# LÍNEA ~140 - Reflexión
llm = ChatGoogleGenerativeAI(
    model=reasoning_model,
    temperature=0.5,  # ⭐ CAMBIAR: Para análisis más/menos creativo
    max_retries=2,
)

# LÍNEA ~200 - Respuesta final
llm = ChatGoogleGenerativeAI(
    model=reasoning_model,
    temperature=0.1,  # ⭐ CAMBIAR: Para respuestas más/menos precisas
    max_retries=2,
)
```

### 🔢 CAMBIAR LÍMITES Y CONTADORES

**Archivo:** `backend/src/agent/configuration.py`

```python
class Configuration(BaseModel):
    # ⭐ CAMBIAR: Número de consultas iniciales (1-10)
    number_of_initial_queries: int = 5  # Era 3
    
    # ⭐ CAMBIAR: Máximo de loops de investigación (1-5)
    max_research_loops: int = 3  # Era 2
```

### 🤖 CAMBIAR MODELOS

**Archivo:** `backend/src/agent/configuration.py`

```python
class Configuration(BaseModel):
    # ⭐ OPCIONES: \"gemini-2.0-flash\", \"gemini-2.5-flash\", \"gemini-2.5-pro\"
    query_generator_model: str = \"gemini-2.5-flash\"  # Era gemini-2.0-flash
    reflection_model: str = \"gemini-2.5-pro\"         # Era gemini-2.5-flash
    answer_model: str = \"gemini-2.5-pro\"             # Mantener para calidad
```

## 🚀 EJEMPLOS PRÁCTICOS

### 📝 EJEMPLO 1: AGENTE DE CÓDIGO SIMPLE

```python
# backend/src/agent/simple_code_agent.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI

def analyze_code(code: str, analysis_type: str = \"general\") -> dict:
    \"\"\"Analiza código con diferentes enfoques\"\"\"
    
    prompts = {
        \"security\": \"Analiza este código buscando vulnerabilidades de seguridad:\",
        \"performance\": \"Analiza este código buscando optimizaciones de rendimiento:\",
        \"style\": \"Analiza este código buscando mejoras de estilo y legibilidad:\",
        \"general\": \"Analiza este código de manera general:\"
    }
    
    llm = ChatGoogleGenerativeAI(
        model=\"gemini-2.5-pro\",
        temperature=0.2,
        api_key=os.getenv(\"GEMINI_API_KEY\"),
    )
    
    prompt = f\"{prompts.get(analysis_type, prompts['general'])}\\n\\n{code}\"
    result = llm.invoke(prompt)
    
    return {
        \"analysis_type\": analysis_type,
        \"code_analyzed\": code[:100] + \"...\" if len(code) > 100 else code,
        \"analysis\": result.content
    }

# Agregar endpoint en app.py
@app.post(\"/api/analyze-code\")
async def code_analysis_endpoint(request: dict):
    code = request.get(\"code\", \"\")
    analysis_type = request.get(\"type\", \"general\")
    return analyze_code(code, analysis_type)
```

### 📊 EJEMPLO 2: AGENTE DE DATOS

```python
# backend/src/agent/data_agent.py
import pandas as pd
import json
from langchain_google_genai import ChatGoogleGenerativeAI

def analyze_data(data: str, data_format: str = \"json\") -> dict:
    \"\"\"Analiza datos en diferentes formatos\"\"\"
    
    try:
        # Procesar datos según formato
        if data_format == \"json\":
            parsed_data = json.loads(data)
            summary = f\"JSON con {len(parsed_data)} elementos\"
        elif data_format == \"csv\":
            # Simular análisis CSV
            lines = data.split('\\n')
            summary = f\"CSV con {len(lines)} filas\"
        else:
            summary = \"Formato de datos no reconocido\"
        
        # Usar LLM para análisis inteligente
        llm = ChatGoogleGenerativeAI(
            model=\"gemini-2.5-flash\",
            temperature=0.1,
            api_key=os.getenv(\"GEMINI_API_KEY\"),
        )
        
        prompt = f\"\"\"
        Analiza estos datos y proporciona:
        1. Resumen de la estructura
        2. Patrones identificados
        3. Posibles insights
        4. Recomendaciones
        
        Datos: {data[:500]}...
        Formato: {data_format}
        \"\"\"
        
        analysis = llm.invoke(prompt)
        
        return {
            \"data_summary\": summary,
            \"format\": data_format,
            \"analysis\": analysis.content,
            \"status\": \"success\"
        }
        
    except Exception as e:
        return {
            \"error\": str(e),
            \"status\": \"error\"
        }
```

## 📋 CHECKLIST PARA AGREGAR AGENTES

### ✅ PASOS BÁSICOS
- [ ] Crear archivo del agente en `backend/src/agent/`
- [ ] Definir función principal del agente
- [ ] Configurar modelo y temperatura apropiados
- [ ] Crear prompt especializado
- [ ] Agregar endpoint en `app.py`
- [ ] Probar con datos de ejemplo

### ✅ PASOS AVANZADOS (OPCIONAL)
- [ ] Crear grafo con StateGraph si necesita múltiples pasos
- [ ] Agregar herramientas personalizadas
- [ ] Implementar validación de entrada
- [ ] Agregar logging y métricas
- [ ] Crear tests unitarios

## 🔧 COMANDOS ÚTILES

```bash
# Probar el sistema actual
cd backend
python examples/cli_research.py \"¿Cuáles son las tendencias en IA 2024?\"

# Ejecutar servidor de desarrollo
make dev

# Probar nuevo agente (después de agregarlo)
curl -X POST http://localhost:2024/api/analyze-code \\
  -H \"Content-Type: application/json\" \\
  -d '{\"code\": \"def hello(): print('hello')\", \"type\": \"style\"}'
```

## 🎯 RECOMENDACIONES FINALES

1. **Empieza simple:** Crea agentes con una sola función antes de hacer grafos complejos
2. **Reutiliza configuración:** Usa la clase `Configuration` existente
3. **Mantén consistencia:** Sigue el patrón de nombres y estructura actual
4. **Prueba incrementalmente:** Agrega un agente a la vez y pruébalo
5. **Documenta cambios:** Comenta qué hace cada nuevo agente

¡Con esta guía puedes agregar fácilmente más agentes especializados sin cambiar la arquitectura principal!