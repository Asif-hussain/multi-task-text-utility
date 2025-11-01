"""
Core tests for OpenRouter AI Safety System
Run: pytest tests/test_core.py -v
"""

import json
import pytest
import sys
import os
from unittest.mock import patch, Mock

# Add project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# Import from src/run_query.py
from src.run_query import call_openrouter


# ============= TEST 1: TOKEN COUNTING =============

@patch('requests.post')
def test_token_counting(mock_post):
    """
    Test that token usage is correctly counted and cost is calculated
    
    Run: pytest tests/test_core.py::test_token_counting -v
    """
    # Mock API response with known token counts
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "choices": [{
            "message": {
                "content": json.dumps({
                    "answer": "Test response",
                    "confidence": "high",
                    "actions": []
                })
            }
        }],
        "usage": {
            "prompt_tokens": 100,
            "completion_tokens": 50,
            "total_tokens": 150
        }
    }
    mock_post.return_value = mock_response
    
    # Call the function from src/run_query.py
    content, metrics = call_openrouter("What is AI?")
    
    # Verify token counts
    assert metrics["prompt_tokens"] == 100
    assert metrics["completion_tokens"] == 50
    assert metrics["total_tokens"] == 150
    
    # Verify cost calculation (100 * 0.00000015 + 50 * 0.0000006)
    expected_cost = round(100 * 0.00000015 + 50 * 0.0000006, 6)
    assert metrics["estimated_cost_usd"] == expected_cost
    
    print("✅ Token counting test passed!")


# ============= TEST 2: JSON SCHEMA VALIDATION =============

@patch('requests.post')
def test_json_schema_validation(mock_post):
    """
    Test that API responses match expected JSON schema
    
    Run: pytest tests/test_core.py::test_json_schema_validation -v
    """
    # Mock API response with valid JSON structure
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "choices": [{
            "message": {
                "content": json.dumps({
                    "answer": "Paris is the capital of France",
                    "confidence": "high",
                    "actions": ["lookup", "verify"]
                })
            }
        }],
        "usage": {
            "prompt_tokens": 50,
            "completion_tokens": 20,
            "total_tokens": 70
        }
    }
    mock_post.return_value = mock_response
    
    # Call the function from src/run_query.py
    content, metrics = call_openrouter("What is the capital of France?")
    
    # Parse and validate JSON structure
    parsed = json.loads(content)
    
    # Verify required fields exist
    assert "answer" in parsed
    assert "confidence" in parsed
    assert "actions" in parsed
    
    # Verify field types
    assert isinstance(parsed["answer"], str)
    assert isinstance(parsed["confidence"], str)
    assert isinstance(parsed["actions"], list)
    
    # Verify values
    assert len(parsed["answer"]) > 0
    assert parsed["confidence"] in ["low", "medium", "high", "unknown"]
    
    print("✅ JSON schema validation test passed!")