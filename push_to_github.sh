#!/bin/bash

# Script para subir el proyecto a GitHub
# Ejecutar este script después de crear el repositorio en GitHub

echo "🚀 Pushing MCP A2A Research Gemini Agent to GitHub..."

# Configurar el remote origin
git remote add origin https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-.git

# Verificar que el remote se agregó correctamente
echo "📡 Remote configured:"
git remote -v

# Push inicial al repositorio
echo "📤 Pushing to GitHub..."
git push -u origin main

echo "✅ Successfully pushed to GitHub!"
echo "🌐 Repository URL: https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-"

# Mostrar el estado final
echo "📊 Final status:"
git status

echo ""
echo "🎉 Your MCP A2A Research Gemini Agent is now on GitHub!"
echo ""
echo "📋 Next steps:"
echo "1. Visit: https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-"
echo "2. Add a description and topics to your repository"
echo "3. Enable GitHub Pages if you want to host documentation"
echo "4. Set up GitHub Actions for CI/CD (optional)"
echo ""
echo "🔧 To start using the MCP server:"
echo "cd backend-mcp"
echo "cp .env.example .env"
echo "# Edit .env with your GEMINI_API_KEY"
echo "make setup && make build && make deploy-compose"