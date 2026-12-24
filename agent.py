import os
from google import genai
from google.genai import types

LOG_FILE = "/data/logs/app.log"
MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")


def read_recent_logs(lines: int = 20) -> str:
    """Reads the last N lines from the application log file."""
    print(f"[TOOL CALLED] read_recent_logs(lines={lines})")
    try:
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            content = f.readlines()
        return "".join(content[-lines:])
    except FileNotFoundError:
        return f"Error: Log file not found at {LOG_FILE}"


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY environment variable.")

    client = genai.Client(api_key=api_key)

    config = types.GenerateContentConfig(
        system_instruction=(
            "You are a concise SRE incident triage agent. "
            "Always call read_recent_logs to inspect the failure before answering. "
            "Respond with: 1) Likely root cause, 2) Key error line, 3) 3-bullet fix plan."
        ),
        tools=[read_recent_logs],
        temperature=0,
    )

    print("Starting log triage agent...")
    response = client.models.generate_content(
        model=MODEL_ID,
        contents="The payments-api service just crashed. Triage it.",
        config=config,
    )

    print("\n=== AGENT DIAGNOSIS ===")
    print(response.text)


if __name__ == "__main__":
    main()
