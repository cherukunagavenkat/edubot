"""Simple granny-style tale from lesson text when Groq API is unreachable."""


def tell_fallback_story(question: str, context: str) -> str:
    bits = [s.strip() for s in context.replace("\n", " ").split(".") if len(s.strip()) > 10]
    facts = ". ".join(bits[:3])
    if facts and not facts.endswith("."):
        facts += "."

    return (
        "Once upon a time, under a quilt of stars, Granny Sage opened her magic science book "
        f"because you asked: *{question}*\n\n"
        f"{facts}\n\n"
        "The end for tonight, little one — but Granny wonders: "
        "what part of the story do you remember best?"
    )
