# Test Suite

## Install

```bash
pip install pytest pytest-mock
```

## Run Tests

```bash
# All tests
pytest tests/test_core.py -v
```

## Expected Output

```
tests/test_core.py::test_token_counting PASSED           [50%]
tests/test_core.py::test_json_schema_validation PASSED   [100%]
======================== 2 passed in 0.12s ========================
```

## Tests Included

- **test_token_counting** - Verifies token usage and cost calculation
- **test_json_schema_validation** - Validates API response structure
