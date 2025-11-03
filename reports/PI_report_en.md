Prompt Implementation Report – Multi-Task Text Utility

## 1. Overview

The Multi-Task Text Utility is a lightweight tool built to generate structured responses from an AI model for customer-support workflows. The main goal was to take a user’s question and return a clean, consistent JSON output that includes an answer, confidence score, and suggested actions.

In addition to the output, the tool tracks key performance metrics like token usage, latency, and estimated cost per request. This makes it easy to monitor both efficiency and budget usage as the system scales.

## 2. Architecture

The application is designed to be simple, modular, and easy to extend. It’s written in Python and uses the OpenRouter API to access the gpt-4o-mini model.

## Structure:

```
multi-task-utility/
├── src/
│   ├── run_query.py         # Main script that handles input, API calls, and metrics
│   └── safety.py            # Moderation and safety handling for adversarial prompts
├── prompts/
│   └── main_prompt.txt      # Template for instruction-based prompting
├── metrics/
│   ├── metrics.json         # Logs of all API runs and performance data
│   └── moderation_log.json  # Logs of moderation decisions for unsafe content
├── reports/
│   └── PI_report_en.md      # Project report
├── tests/
│   └── test_core.py         # Basic validation test
├── .env.example             # Example environment file (copy to .env and update API key)
├── .env                     # Actual environment variables (not pushed to repo)
├── requirements.txt         # Project dependencies
└── README.md                # Setup and usage guide

```

Flow Summary:

The user inputs a question in the terminal.

The app loads a base prompt and inserts the user’s question dynamically.

A request is sent to OpenRouter using requests with proper authorization.

The response is parsed and formatted into valid JSON.

Token usage, latency, and estimated cost are calculated and stored in metrics/metrics.json.

This approach keeps everything isolated, reproducible, and easy to test.

## 3. Prompt Engineering Technique

The project uses an instruction-based prompt — a simple but powerful technique that gives the model clear directions on what to do and how to format the response.

Here’s an example snippet from the base prompt:

<TASK>
You are a support helper assistant that must always reply in JSON format.

Instruction:
Answer the question clearly and concisely.
Estimate confidence between 0 and 1.
Provide 1–3 recommended next actions.

Example JSON:
{
"answer": "The issue can be resolved by restarting the app.",
"confidence": 0.92,
"actions": ["Restart the app", "Check internet connection"]
}

Now respond to this question:
"{{question}}"

Why this method:
This keeps responses structured and predictable, which is critical for downstream integration (like dashboards or automation scripts). It also helps reduce “hallucinations” by telling the model to explicitly admit uncertainty rather than guessing.

## 4. Metrics Summary

During initial testing, I ran several sample queries such as:

“What is AI?”

“Explain microservices briefly.”

“How can I reset my password?”

Here’s an example result from one of the runs:

## Metric Value

```
| Metric              | Value     |
|---------------------|-----------|
| Prompt Tokens       | 28        |
| Completion Tokens   | 37        |
| Total Tokens        | 65        |
| Latency (ms)        | 610       |
| Estimated Cost (USD)| 0.00003   |

```

All of these metrics are automatically appended to metrics/metrics.json, which makes it easy to analyze token usage and latency trends over time.

## 5. Challenges and Lessons Learned

1. Authentication Errors:
   Initially, I faced 401 Unauthorized errors from OpenRouter. This was due to missing or improperly loaded environment variables. Using python-dotenv to load the .env file resolved this.

1. Ensuring Valid JSON:
   The model sometimes returned plain text instead of strict JSON. I added a validation step in the script that checks for valid JSON and wraps the response safely if needed.

1. Token Cost Conversion:
   Environment variables store the token pricing as strings, so I had to explicitly convert them to float before calculating estimated costs to avoid TypeError.

1. Future Improvements

There are a few areas I plan to improve:

Implemented a moderation middleware for handling unsafe or adversarial inputs.

Added a retry mechanism for failed API requests to improve reliability.

Enhanced prompt design with few-shot examples to improve output consistency.

Plan to add a lightweight web interface for easier access and testing.

## 7. Conclusion

The Multi-Task Text Utility successfully demonstrates a reliable, measurable, and well-structured way to interact with LLMs through the OpenRouter API. By combining prompt engineering, structured outputs, and metric tracking, the system sets a strong foundation for integrating AI safely into customer-support or data-driven workflows.

This project reinforced how valuable prompt design, transparency, and logging are when working with generative AI not just for accuracy, but also for long-term maintainability and trust.
