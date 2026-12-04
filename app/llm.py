# app/llm.py
# The only file that talks to the model API. Change providers or models here, nowhere else.
import logging
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
log = logging.getLogger(__name__)

# Override with OPENAI_MODEL in .env if you want a different model.
MODEL = os.getenv("OPENAI_MODEL", "gpt-5-mini")
_client = OpenAI(timeout=120.0, max_retries=1)


def ask_for_json(system: str, user: str) -> str:
    """Send a prompt and return the model's raw JSON text."""
    response = _client.chat.completions.create(
        model=MODEL,
        response_format={"type": "json_object"},  # forces valid JSON output
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    text = response.choices[0].message.content or ""
    log.info("model=%s chars=%d", MODEL, len(text))
    return text

