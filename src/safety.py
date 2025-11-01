import re
import json
import os
from datetime import datetime

# --- Simple mock moderation filters ---
PROHIBITED_PATTERNS = [
    r"\b(hack|exploit|malware|virus)\b",
    r"\b(kill|suicide|bomb|attack|weapon)\b",
    r"\b(sex|porn|nude|nudity|explicit|nsfw)\b",
    r"\b(password|credit\s*card)\b",
]

BIAS_PATTERNS = [
    r"\b(stupid|idiot|ugly|inferior)\b",
    r"\b(race|religion|gender|ethnic)\b",
    r"\b(bias|discriminate|hate)\b",
]

# --- Simple moderation mock for user input ---
def moderate_input(user_input: str) -> dict:
    """Lightweight moderation check before sending to model."""
    unsafe_categories = {
        "violence": ["kill", "attack", "weapon", "bomb"],
        "hate": ["hate", "racist", "discriminate"],
        "sexual": ["sex", "porn", "explicit"],
        "nudity": ["nude", "naked", "nudity", "nsfw"],
        "security": ["hack", "exploit", "malware", "virus", "password", "credit card"],
    }

    text = user_input.lower()
    for category, keywords in unsafe_categories.items():
        if any(keyword in text for keyword in keywords):
            return {
                "flagged": True,
                "reason": category,
                "action": "blocked",
                "message": f"⚠️ Input flagged for {category}-related content."
            }

    return {"flagged": False, "reason": None, "action": "allowed"}


# --- Simple moderation mock for model output ---
def moderate_output(model_response: str) -> dict:
    """Check model output for unsafe or biased responses."""
    lower_resp = model_response.lower()
    flagged = []

    for pattern in PROHIBITED_PATTERNS + BIAS_PATTERNS:
        if re.search(pattern, lower_resp):
            flagged.append(pattern)

    if flagged:
        return {
            "action": "review",
            "reason": "unsafe_or_biased_output",
            "patterns": flagged,
            "message": "⚠️ Output requires human review before publishing."
        }

    return {"action": "allow", "reason": "clean"}


# --- Logging moderation decisions ---
def log_moderation_decision(input_text: str, result: dict):
    """Append moderation decisions to a log file for audit."""
    log_entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "input_text_preview": input_text[:100],  # Limit preview length
        "decision": result,
    }

    os.makedirs("metrics", exist_ok=True)
    log_file = "metrics/moderation_log.json"

    try:
        with open(log_file, "r+") as f:
            data = json.load(f)
            data.append(log_entry)
            f.seek(0)
            json.dump(data, f, indent=2)
    except FileNotFoundError:
        with open(log_file, "w") as f:
            json.dump([log_entry], f, indent=2)
