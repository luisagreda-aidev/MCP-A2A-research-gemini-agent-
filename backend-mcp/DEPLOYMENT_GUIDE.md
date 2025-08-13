# 🚀 Guía de Deployment - Research Agent MCP Server

Esta guía te llevará paso a paso para deployar el Research Agent MCP Server completamente funcional.

## 📋 Checklist Pre-Deployment

- [ ] Python 3.11+ instalado
- [ ] UV instalado (`curl -LsSf https://astral.sh/uv/install.sh | sh`)
- [ ] Docker instalado (opcional pero recomendado)
- [ ] API Key de Google Gemini obtenida
- [ ] Acceso al directorio del proyecto

## 🎯 Deployment Rápido (5 minutos)

### Opción 1: Docker Compose (Recomendado)

```bash
# 1. Configurar entorno
cd backend-mcp
cp .env.example .env
# Editar .env con tu GEMINI_API_KEY

# 2. Hacer scripts ejecutables
chmod +x scripts/*.sh

# 3. Deploy completo
make setup
make build
make deploy-compose

# 4. Verificar
make compose-logs
```

### Opción 2: Deployment Manual

```bash
# 1. Instalar dependencias
make install

# 2. Configurar entorno
make setup
# Editar .env con tu GEMINI_API_KEY

# 3. Ejecutar tests
make test

# 4. Ejecutar servidor
make run-http  # Para HTTP
# O
make run       # Para STDIO
```

## 🔧 Configuraciones Específicas

### Para Claude Desktop

1. **Configurar el servidor**:
```bash
make build
make deploy  # STDIO mode
```

2. **Configurar Claude Desktop**:
```bash
# Copiar configuración
cp examples/claude_desktop_config.json ~/.config/claude-desktop/claude_desktop_config.json

# Editar con tu API key
nano ~/.config/claude-desktop/claude_desktop_config.json
```

3. **Reiniciar Claude Desktop**

### Para Clientes Web/HTTP

1. **Iniciar servidor HTTP**:
```bash
make deploy-http
```

2. **Verificar funcionamiento**:
```bash
curl http://localhost:8000/health
```

3. **Usar cliente de ejemplo**:
```bash
make example
```

### Para Desarrollo

1. **Servidor de desarrollo**:
```bash
make run-dev
```

2. **Con hot-reload**:
```bash
docker-compose up research-agent-dev
```

## 📊 Verificación del Deployment

### 1. Health Check

```bash
# Para HTTP
curl http://localhost:8000/health

# Para Docker
docker exec research-agent-http python -c "print('✅ Server running')"
```

### 2. Test de Funcionalidad

```bash
# Ejecutar cliente de ejemplo
make example

# O test manual con curl
curl -X POST http://localhost:8000/mcp/tools/quick_research \
  -H "Content-Type: application/json" \
  -d '{"query": "What is AI?"}'
```

### 3. Verificar Logs

```bash
# Docker Compose
make compose-logs

# Docker manual
docker logs research-agent-http

# Local
make logs
```

## 🔍 Troubleshooting

### Problema: "GEMINI_API_KEY is not set"

**Solución**:
```bash
# Verificar variable
echo $GEMINI_API_KEY

# Configurar en .env
echo "GEMINI_API_KEY=your_api_key_here" >> .env

# O exportar
export GEMINI_API_KEY=your_api_key_here
```

### Problema: "Docker image not found"

**Solución**:
```bash
# Build la imagen
make build

# Verificar
docker images | grep research-agent-mcp
```

### Problema: "Port already in use"

**Solución**:
```bash
# Cambiar puerto
MCP_PORT=8001 make run-http

# O en docker-compose
echo "MCP_PORT=8001" >> .env
make compose-up
```

### Problema: "Permission denied" en scripts

**Solución**:
```bash
# Hacer ejecutables
chmod +x scripts/*.sh

# O usar make
make setup
```

## 📈 Monitoreo en Producción

### 1. Configurar Logging

```bash
# En .env
LOG_LEVEL=INFO
ENABLE_DEBUG=false
```

### 2. Configurar Métricas

```bash
# Habilitar métricas
echo "ENABLE_METRICS=true" >> .env

# Iniciar con métricas
docker-compose --profile metrics up -d
```

### 3. Backup Automático

```bash
# Crear backup
make backup

# Programar con cron
echo "0 2 * * * cd /path/to/backend-mcp && make backup" | crontab -
```

## 🔄 Actualizaciones

### Actualizar Código

```bash
# Pull cambios
git pull origin main

# Rebuild
make build

# Redeploy
make compose-down
make compose-up
```

### Actualizar Dependencias

```bash
# Actualizar con UV
uv sync --upgrade

# Rebuild Docker
make build
```

## 🌐 Deployment en Producción

### 1. Configuración de Seguridad

```bash
# En .env
MCP_AUTH_ENABLED=true
MCP_API_KEY=your_secure_api_key

# Configurar firewall
sudo ufw allow 8000/tcp
```

### 2. Reverse Proxy (Nginx)

```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location / {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### 3. SSL/HTTPS

```bash
# Con Certbot
sudo certbot --nginx -d your-domain.com
```

### 4. Systemd Service

```ini
# /etc/systemd/system/research-agent-mcp.service
[Unit]
Description=Research Agent MCP Server
After=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/path/to/backend-mcp
ExecStart=/usr/bin/make compose-up
ExecStop=/usr/bin/make compose-down

[Install]
WantedBy=multi-user.target
```

```bash
# Habilitar servicio
sudo systemctl enable research-agent-mcp
sudo systemctl start research-agent-mcp
```

## 📞 Soporte

### Logs Importantes

```bash
# Logs del servidor
make logs

# Logs de Docker
docker logs research-agent-http

# Logs del sistema
journalctl -u research-agent-mcp
```

### Comandos de Diagnóstico

```bash
# Estado del sistema
make health
make stats

# Información del contenedor
docker inspect research-agent-http

# Procesos
docker exec research-agent-http ps aux
```

### Contacto

- **Issues**: GitHub Issues
- **Documentación**: README.md
- **Ejemplos**: examples/

## ✅ Checklist Post-Deployment

- [ ] Servidor responde en el puerto configurado
- [ ] Health check pasa
- [ ] Logs no muestran errores críticos
- [ ] Cliente de ejemplo funciona
- [ ] Backup configurado
- [ ] Monitoreo activo
- [ ] Documentación actualizada

¡Tu Research Agent MCP Server está listo para usar! 🎉