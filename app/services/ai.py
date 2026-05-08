import httpx

from app.core.config import get_settings

settings = get_settings()


async def get_ai_rate_data(article_body: str) -> str:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured")

    url = "https://api.openai.com/v1/responses"

    headers = {
        "Authorization": f"Bearer {settings.openai_api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": settings.openai_model,
        "input": (
            "Analyze this text and estimate the probability that it was written by AI "
            f"from 0 to 1. Return a short explanation.\n\n{article_body}"
        ),
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()

        data = response.json()

        try:
            result_text = data["output"][0]["content"][0]["text"].strip()
        except (KeyError, IndexError):
            result_text = "OpenAI response did not contain text output."

        return result_text
    
