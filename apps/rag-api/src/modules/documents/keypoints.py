from src.core.settings import settings
from src.lib.openai import openai_client

_SYSTEM_PROMPT = """Extract only the important key information from this text.
Focus on: dates, numbers, statistics, names, organizations, decisions, deadlines, and critical facts.
Skip filler, introductions, and generic statements.
Return as bullet points using "- " prefix, one per line.
Keep each bullet concise and factual."""


async def extract_keypoints(page_text: str) -> str:
    response = await openai_client.chat.completions.create(
        model=settings.openai_model,
        messages=[
            {"role": "system", "content": _SYSTEM_PROMPT},
            {"role": "user", "content": page_text},
        ],
        temperature=0,
    )
    return response.choices[0].message.content or ""
