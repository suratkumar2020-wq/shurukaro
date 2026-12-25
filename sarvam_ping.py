"""Request one short Hinglish nudge from Sarvam Conversations V2."""

import os
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI


def main():
    load_dotenv(Path(__file__).with_name(".env"))
    api_key = os.getenv("SARVAM_API_KEY", "").strip()
    if not api_key or api_key == "your_indus_api_key_here":
        raise SystemExit("Set SARVAM_API_KEY in .env before running the smoke test.")

    try:
        client = SarvamAI(api_subscription_key=api_key)
        response = client.chat.completions_v2(
            model="sarvam-105b-conversations",
            messages=[
                {
                    "role": "user",
                    "content": (
                        "In one short, friendly Hinglish line, encourage me to stop "
                        "procrastinating and start working for just five minutes."
                    ),
                }
            ],
            max_tokens=100,
        )
        print(response.choices[0].message.content)
    except Exception as exc:
        raise SystemExit(f"Sarvam smoke test failed ({type(exc).__name__}).") from None


if __name__ == "__main__":
    main()
