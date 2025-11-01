"""
Multi-Task Text Utility for Customer Support Helper
This script accepts user questions and returns structured JSON responses
with confidence scores, recommended actions, and comprehensive metrics.

Usage:
    python -m src.run_query
    python -m src.run_query "What is your return policy?"
"""

import os
import json
import time
import requests
from datetime import datetime, timezone
from dotenv import load_dotenv
from src.safety import moderate_input, moderate_output, log_moderation_decision

# ============= LOAD ENVIRONMENT VARIABLES =============
load_dotenv()  # loads variables from .env file

# ============= CONFIG =============
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

MODEL = os.getenv("MODEL", "openai/gpt-4o-mini")  # or "anthropic/claude-3.5-sonnet"
BASE_URL = "https://openrouter.ai/api/v1/chat/completions"

# =================================

def call_openrouter(prompt):
    """Send a prompt to the OpenRouter API and return the model's response and performance metrics."""

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    print("\n--- Sending request to OpenRouter API ---", MODEL)
    payload = {
        "model": MODEL,
        "messages": [
            # We already added a system prompt in main_prompt.txt so no need to add here.
            # {"role": "system", "content": "You are a helpful AI assistant. Always return valid JSON output."},
            {"role": "user", "content": prompt}
        ],
        "temperature": float(os.getenv("TEMPERATURE", 0.1)),
    }

    start_time = time.time()
    try:
        response = requests.post(BASE_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error contacting OpenRouter API: {e}")
        return None, {}
    latency_ms = (time.time() - start_time) * 1000

    if response.status_code != 200:
        raise Exception(f"Error {response.status_code}: {response.text}")

    data = response.json()

    # Extract completion and token usage
    content = data["choices"][0]["message"]["content"]
    usage = data.get("usage", {})
    prompt_tokens = usage.get("prompt_tokens", 0)
    completion_tokens = usage.get("completion_tokens", 0)
    total_tokens = usage.get("total_tokens", prompt_tokens + completion_tokens)
    # Convert string env vars to float safely
    cost_input = float(os.getenv("COST_PER_INPUT_TOKEN", "0.00000015"))
    cost_output = float(os.getenv("COST_PER_OUTPUT_TOKEN", "0.0000006"))

    estimated_cost_usd = round(
        prompt_tokens * cost_input + completion_tokens * cost_output, 6
    )

    metrics = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": total_tokens,
        "latency_ms": round(latency_ms, 2),
        "estimated_cost_usd": estimated_cost_usd
    }

    return content, metrics


def main():
    """
    Entry point for the Multi-Task Text Utility.
    Handles input, moderation, API call, response parsing, and metrics logging.
    """
    user_input = input("Enter your question: ")

    # --- Safety check before sending to model ---
    moderation_result = moderate_input(user_input)

    if moderation_result["action"] == "blocked":
        log_moderation_decision(user_input, moderation_result)
        print("Unsafe or restricted content detected. Please try a different question.")
        return
    # Load base prompt
    with open("prompts/main_prompt.txt", "r") as f:
        base_prompt = f.read()

    full_prompt = base_prompt.replace("{{question}}", user_input)

    response, metrics = call_openrouter(full_prompt)

    # --- Safety check after model output ---
    output_check = moderate_output(response)

    if output_check["action"] != "allow":
        log_moderation_decision(response, output_check)
        print("The model output was flagged for review. Proceed with caution.\n")

    # Validate JSON output
    try:
        parsed = json.loads(response)
    except json.JSONDecodeError:
        print("Invalid JSON returned. Wrapping content manually.")
        parsed = {"answer": response.strip(), "confidence": "unknown", "actions": []}

    print("\n=== AI Response ===")
    print(json.dumps(parsed, indent=2))

    # Save metrics
    save_metrics(metrics)

    
def save_metrics(metrics, path="metrics/metrics.json"):
    """Append run metrics to the metrics log file."""
    os.makedirs("metrics", exist_ok=True)
    metrics_path = "metrics/metrics.json"

    if not os.path.exists(metrics_path):
        with open(metrics_path, "w") as f:
            json.dump([], f)

    with open(metrics_path, "r+") as f:
        data = json.load(f)
        data.append(metrics)
        f.seek(0)
        json.dump(data, f, indent=2)

    print("\n=== Metrics ===")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main() # call the main function.
