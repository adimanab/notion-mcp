from openai import OpenAI
from .config import (
    get_api_key,
    get_model_name,
    get_base_url,
    get_temperature
)

client = OpenAI(
    api_key=get_api_key(),
    base_url=get_base_url() or None
)

MODEL = get_model_name()
TEMP = get_temperature()


def generate_response(messages: list, tools=None):
    """
    Convert internal message format → safe API input
    """

    response = client.chat.completions.create(
        model=MODEL,
        temperature=TEMP,
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    msg = response.choices[0].message

    return {
        "content": msg.content,
        "tool_calls": getattr(msg, "tool_calls", None)
    }