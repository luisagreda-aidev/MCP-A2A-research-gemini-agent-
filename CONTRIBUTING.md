# 🤝 Contributing to MCP A2A Research Gemini Agent

Thank you for your interest in contributing to the MCP A2A Research Gemini Agent! This document provides guidelines and information for contributors.

## 🎯 Project Overview

This project provides a complete research agent system with two main implementations:
- **Full-stack web application** (React + FastAPI)
- **MCP Server** for universal AI client integration

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend)
- Docker (optional but recommended)
- UV package manager (recommended)
- Git

### Setup Development Environment

1. **Clone the repository**:
```bash
git clone https://github.com/luisagreda-aidev/MCP-A2A-research-gemini-agent-.git
cd MCP-A2A-research-gemini-agent-
```

2. **Run setup script**:
```bash
chmod +x setup_project.sh
./setup_project.sh
```

3. **Configure environment**:
```bash
# Edit .env files with your GEMINI_API_KEY
cp backend/.env.example backend/.env
cp backend-mcp/.env.example backend-mcp/.env
```

## 🏗️ Project Structure

```
├── frontend/           # React TypeScript application
├── backend/           # Original FastAPI + LangGraph
├── backend-mcp/       # MCP Server implementation
├── docs/             # Documentation
└── scripts/          # Utility scripts
```

## 🔧 Development Workflow

### Backend Development

```bash
cd backend
uv sync
uv run src/agent/app.py
```

### MCP Server Development

```bash
cd backend-mcp
make install
make run-dev
```

### Frontend Development

```bash
cd frontend
npm install
npm run dev
```

## 🧪 Testing

### Run All Tests

```bash
# MCP Server tests
cd backend-mcp
make test

# Backend tests
cd backend
uv run pytest
```

### Specific Test Categories

```bash
# Unit tests
make test-unit

# Integration tests
make test-integration

# Linting
make lint

# Type checking
make type-check
```

## 📝 Code Style

### Python

- **Formatter**: Black
- **Linter**: Ruff
- **Type Checker**: MyPy
- **Line Length**: 88 characters

```bash
# Format code
make format

# Check linting
make lint
```

### TypeScript/React

- **Formatter**: Prettier
- **Linter**: ESLint
- **Style Guide**: Standard TypeScript conventions

```bash
cd frontend
npm run lint
npm run format
```

## 🔀 Contribution Process

### 1. Fork and Clone

```bash
# Fork the repository on GitHub
git clone https://github.com/YOUR_USERNAME/MCP-A2A-research-gemini-agent-.git
cd MCP-A2A-research-gemini-agent-
```

### 2. Create Feature Branch

```bash
git checkout -b feature/your-feature-name
```

### 3. Make Changes

- Follow the code style guidelines
- Add tests for new functionality
- Update documentation as needed
- Ensure all tests pass

### 4. Commit Changes

```bash
git add .
git commit -m "feat: add your feature description"
```

**Commit Message Format**:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes
- `refactor:` - Code refactoring
- `test:` - Test additions/changes
- `chore:` - Maintenance tasks

### 5. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment details**:
   - OS and version
   - Python version
   - Node.js version (if frontend related)
   - Docker version (if applicable)

2. **Steps to reproduce**:
   - Clear, numbered steps
   - Expected vs actual behavior
   - Error messages or logs

3. **Additional context**:
   - Screenshots (if applicable)
   - Configuration files (without sensitive data)
   - Related issues or PRs

## 💡 Feature Requests

For feature requests, please provide:

1. **Use case description**
2. **Proposed solution**
3. **Alternative solutions considered**
4. **Additional context**

## 📚 Documentation

### Adding Documentation

- Update relevant README files
- Add inline code comments
- Update API documentation
- Include examples for new features

### Documentation Structure

```
docs/
├── api/              # API documentation
├── deployment/       # Deployment guides
├── examples/         # Usage examples
└── architecture/     # System architecture
```

## 🔒 Security

### Reporting Security Issues

Please report security vulnerabilities privately to:
- Email: [security contact]
- GitHub Security Advisories

### Security Guidelines

- Never commit API keys or secrets
- Use environment variables for configuration
- Follow secure coding practices
- Keep dependencies updated

## 🏷️ Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):
- `MAJOR.MINOR.PATCH`
- Major: Breaking changes
- Minor: New features (backward compatible)
- Patch: Bug fixes

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] Version bumped
- [ ] Changelog updated
- [ ] Docker images built
- [ ] Release notes prepared

## 🤔 Questions and Support

### Getting Help

1. **Check existing issues** on GitHub
2. **Read the documentation** in README files
3. **Ask questions** in GitHub Discussions
4. **Join community** channels (if available)

### Community Guidelines

- Be respectful and inclusive
- Help others when possible
- Follow the code of conduct
- Provide constructive feedback

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 🙏 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to MCP A2A Research Gemini Agent! 🎉