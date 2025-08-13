"""
Tests para el servidor MCP de investigación
"""

import pytest
import asyncio
import os
from unittest.mock import AsyncMock, patch, MagicMock

# Configurar variables de entorno para tests
os.environ["GEMINI_API_KEY"] = "test_key"

from src.mcp_server import research_agent, quick_research, deep_research


@pytest.fixture
def mock_graph_result():
    """Mock del resultado del grafo de investigación"""
    return {
        "messages": [
            MagicMock(content="Test research result with citations")
        ],
        "sources_gathered": [
            {
                "label": "test_source",
                "short_url": "https://test.com/short",
                "value": "https://test.com/full"
            }
        ],
        "search_query": ["test query 1", "test query 2"],
        "web_research_result": ["Test research content"],
        "research_loop_count": 2
    }


@pytest.mark.asyncio
async def test_research_agent_success(mock_graph_result):
    """Test successful research execution"""
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(return_value=mock_graph_result)
        
        result = await research_agent(
            query="test topic",
            max_research_loops=2,
            initial_queries=3,
            model="gemini-2.5-pro"
        )
        
        assert result["success"] is True
        assert result["query"] == "test topic"
        assert "Test research result" in result["answer"]
        assert len(result["sources"]) == 1
        assert result["metadata"]["research_loops"] == 2
        assert result["metadata"]["model_used"] == "gemini-2.5-pro"


@pytest.mark.asyncio
async def test_research_agent_error_handling():
    """Test error handling in research agent"""
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(side_effect=Exception("Test error"))
        
        result = await research_agent(
            query="test topic",
            max_research_loops=2,
            initial_queries=3
        )
        
        assert result["success"] is False
        assert "Test error" in result["error"]
        assert result["query"] == "test topic"
        assert result["error_type"] == "Exception"


@pytest.mark.asyncio
async def test_quick_research(mock_graph_result):
    """Test quick research configuration"""
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(return_value=mock_graph_result)
        
        result = await quick_research("test topic")
        
        assert result["success"] is True
        assert result["metadata"]["max_loops_configured"] == 1
        assert result["metadata"]["initial_queries"] == 2
        assert result["metadata"]["model_used"] == "gemini-2.0-flash"


@pytest.mark.asyncio
async def test_deep_research(mock_graph_result):
    """Test deep research configuration"""
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(return_value=mock_graph_result)
        
        result = await deep_research("test topic")
        
        assert result["success"] is True
        assert result["metadata"]["max_loops_configured"] == 3
        assert result["metadata"]["initial_queries"] == 5
        assert result["metadata"]["model_used"] == "gemini-2.5-pro"


@pytest.mark.asyncio
async def test_parameter_validation():
    """Test parameter validation"""
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(return_value={
            "messages": [MagicMock(content="test")],
            "sources_gathered": [],
            "search_query": [],
            "web_research_result": [],
            "research_loop_count": 0
        })
        
        # Test max_research_loops bounds
        result = await research_agent("test", max_research_loops=10)
        assert result["metadata"]["max_loops_configured"] == 5  # Should be capped at 5
        
        result = await research_agent("test", max_research_loops=0)
        assert result["metadata"]["max_loops_configured"] == 1  # Should be at least 1
        
        # Test initial_queries bounds
        result = await research_agent("test", initial_queries=15)
        assert result["metadata"]["initial_queries"] == 10  # Should be capped at 10
        
        result = await research_agent("test", initial_queries=0)
        assert result["metadata"]["initial_queries"] == 1  # Should be at least 1


def test_environment_variables():
    """Test that required environment variables are set"""
    assert os.getenv("GEMINI_API_KEY") is not None


@pytest.mark.asyncio
async def test_context_logging():
    """Test context logging functionality"""
    mock_ctx = AsyncMock()
    
    with patch('src.mcp_server.graph') as mock_graph:
        mock_graph.ainvoke = AsyncMock(return_value={
            "messages": [MagicMock(content="test")],
            "sources_gathered": [],
            "search_query": [],
            "web_research_result": [],
            "research_loop_count": 1
        })
        
        await research_agent("test topic", ctx=mock_ctx)
        
        # Verify logging calls
        mock_ctx.info.assert_called()
        assert any("Starting research" in str(call) for call in mock_ctx.info.call_args_list)


if __name__ == "__main__":
    pytest.main([__file__])