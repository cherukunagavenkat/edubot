from groq import APIConnectionError, APIStatusError, GroqError, RateLimitError

from src.config import GROQ_API_KEY, GROQ_MODEL, TOP_K
from src.fallback_story import tell_fallback_story
from src.groq_client import get_groq_client
from src.prompts import SYSTEM_PROMPT, build_user_prompt
from src.vectorstore import get_index


def retrieve(query: str, n_results: int = TOP_K) -> str:
    return get_index().query(query, top_k=n_results)


def generate_story(question: str, history: list[dict] | None = None) -> str:
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to a .env file in the project root."
        )

    context = retrieve(question)
    if not context.strip():
        return (
            "Oh my dear, Granny could not find that tale in her magic book. "
            "Try asking about plants, animals, water, weather, your body, "
            "living and non-living things, or staying safe!"
        )

    messages: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]
    if history:
        for turn in history[-6:]:
            messages.append({"role": turn["role"], "content": turn["content"]})
    messages.append(
        {"role": "user", "content": build_user_prompt(question, context)}
    )

    try:
        client = get_groq_client()
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=350,
        )
        return response.choices[0].message.content or ""
    except APIConnectionError:
        story = tell_fallback_story(question, context)
        return (
            story
            + "\n\n---\n*Granny could not reach the story cloud (Groq). "
            "You still got facts from her book. Check internet, VPN, or `.env` API key, "
            "then click **Test Groq** in the sidebar.*"
        )
    except RateLimitError:
        return tell_fallback_story(question, context) + (
            "\n\n---\n*Too many requests to Groq — Granny told a book story instead. "
            "Wait a minute and try again.*"
        )
    except APIStatusError as exc:
        if exc.status_code == 401:
            raise ValueError(
                "Invalid GROQ_API_KEY. Get a new key at console.groq.com and update .env"
            ) from exc
        if exc.status_code == 404:
            raise ValueError(
                f"Model '{GROQ_MODEL}' not found. Try GROQ_MODEL=llama-3.3-70b-versatile in .env"
            ) from exc
        raise
    except GroqError:
        raise
