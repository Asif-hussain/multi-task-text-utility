# 🧠 Multi-Task Text Utility

A lightweight AI assistant that returns structured JSON responses for user queries.  
It includes confidence estimation, suggested next actions, and per-query metrics such as tokens, latency, and estimated USD cost.  
Built for the **Andela Gen AI Assignment**.

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd multi-task-text-utility
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv multitasktextutility
```

**Windows**

```bash
multitasktextutility\Scripts\activate
```

**macOS / Linux**

```bash
source multitasktextutility/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example environment file and add your API key:

```bash
cp .env.example .env
```

Open `.env` and replace:

```
OPENROUTER_API_KEY=your_api_key_here
```

If using a different model than `gpt-4o-mini`, also update token cost values:

```
COST_PER_INPUT_TOKEN=0.0000015
COST_PER_OUTPUT_TOKEN=0.000002
```

---

### 5. Run the Script

```bash
python -m src.run_query
```

Enter your question and view the JSON response directly in the terminal.

---

## 📊 Logs and Metrics

All metrics are stored in the `metrics/` folder.

| File                          | Description                                                                |
| ----------------------------- | -------------------------------------------------------------------------- |
| `metrics/metrics.json`        | Contains timestamp, tokens (prompt, completion, total), latency, and cost. |
| `metrics/moderation_log.json` | Logs moderation issues for failed or unsafe prompts.                       |

If a prompt fails, check `metrics/moderation_log.json` for details.

---

## 💬 Prompt Template

The instruction-based prompt file is:

```
prompts/main_prompt.txt
```

It defines how the assistant formats JSON responses with fields:

- `answer`
- `confidence`
- `actions`

You can modify this file to test different prompt engineering techniques.

---

## 🧾 Project Report

A detailed explanation of the architecture, metrics, and prompt design is available here:

```
reports/PI_report_en.md
```

---

## 🧪 Test Suite

### Install

```bash
pip install pytest pytest-mock
```

### Run Tests

```bash
# All tests
pytest tests/test_core.py -v
```

### Expected Output

```
tests/test_core.py::test_token_counting PASSED           [50%]
tests/test_core.py::test_json_schema_validation PASSED   [100%]
======================== 2 passed in 0.12s ========================
```

### Tests Included

- **test_token_counting** — Verifies token usage and cost calculation
- **test_json_schema_validation** — Validates JSON structure returned by the model

---

## ✅ Summary

| Component         | Description                   |
| ----------------- | ----------------------------- |
| Main Script       | `src/run_query.py`            |
| Prompt Template   | `prompts/main_prompt.txt`     |
| Metrics Log       | `metrics/metrics.json`        |
| Moderation Log    | `metrics/moderation_log.json` |
| Report            | `reports/PI_report_en.md`     |
| Environment Setup | `.env.example → .env`         |

---

## 💡 Notes

- If JSON output fails, check both terminal output and `metrics/moderation_log.json`.
- You can adjust model name or temperature for experimentation.
- Metrics (tokens, cost, latency) are automatically logged after every query.

---
