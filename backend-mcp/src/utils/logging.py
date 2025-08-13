"""
Configuración de logging para el servidor MCP
"""

import logging
import os
import sys
from datetime import datetime
from typing import Optional


def setup_logging(
    level: str = "INFO",
    log_file: Optional[str] = None,
    enable_debug: bool = False
) -> logging.Logger:
    """
    Configura el sistema de logging para el servidor MCP.
    
    Args:
        level: Nivel de logging (DEBUG, INFO, WARNING, ERROR)
        log_file: Archivo de log opcional
        enable_debug: Habilitar modo debug
    
    Returns:
        Logger configurado
    """
    # Configurar nivel
    log_level = getattr(logging, level.upper(), logging.INFO)
    if enable_debug:
        log_level = logging.DEBUG
    
    # Crear logger
    logger = logging.getLogger("research-agent-mcp")
    logger.setLevel(log_level)
    
    # Evitar duplicar handlers
    if logger.handlers:
        return logger
    
    # Formato de log
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Handler para consola
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.setLevel(log_level)
    logger.addHandler(console_handler)
    
    # Handler para archivo si se especifica
    if log_file:
        # Crear directorio si no existe
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        file_handler.setLevel(log_level)
        logger.addHandler(file_handler)
    
    return logger


def get_logger(name: str = "research-agent-mcp") -> logging.Logger:
    """
    Obtiene un logger configurado.
    
    Args:
        name: Nombre del logger
    
    Returns:
        Logger
    """
    return logging.getLogger(name)


class MCPLoggerAdapter(logging.LoggerAdapter):
    """
    Adaptador de logger para agregar contexto MCP.
    """
    
    def __init__(self, logger: logging.Logger, extra: dict):
        super().__init__(logger, extra)
    
    def process(self, msg, kwargs):
        """Procesa el mensaje agregando contexto"""
        return f"[MCP] {msg}", kwargs


def create_mcp_logger(context: dict = None) -> MCPLoggerAdapter:
    """
    Crea un logger con contexto MCP.
    
    Args:
        context: Contexto adicional para el logger
    
    Returns:
        Logger adaptado con contexto MCP
    """
    base_logger = get_logger()
    extra = context or {}
    return MCPLoggerAdapter(base_logger, extra)