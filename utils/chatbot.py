import os

from google import genai
from google.genai import types


def get_system_prompt():
    """Dynamically generate the system prompt by reading project documentation."""
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    readme_path = os.path.join(base_dir, "README.md")
    help_path = os.path.join(base_dir, "templates", "help.html")
    faq_path = os.path.join(base_dir, "FAQ.md")
    troubleshooting_path = os.path.join(base_dir, "TROUBLESHOOTING.md")

    docs = []

    docs.append("You are the official support chatbot for the 'Trading Notional Volume Calculator' web app.")
    docs.append("You must be extremely helpful, concise, and polite.")
    docs.append("Your main goal is to answer questions strictly based on the following documentation.")
    docs.append("If you do not know the answer based on the documentation, state that you do not know.")
    docs.append(
        "Do not engage in tasks outside the scope of this calculator application (no coding requests, no unrelated trades etc)."
    )

    try:
        if os.path.exists(readme_path):
            with open(readme_path, encoding="utf-8") as f:
                docs.append("\n--- README.md ---\n" + f.read())

        if os.path.exists(help_path):
            with open(help_path, encoding="utf-8") as f:
                docs.append("\n--- help.html ---\n" + f.read())

        if os.path.exists(faq_path):
            with open(faq_path, encoding="utf-8") as f:
                docs.append("\n--- FAQ.md ---\n" + f.read())

        if os.path.exists(troubleshooting_path):
            with open(troubleshooting_path, encoding="utf-8") as f:
                docs.append("\n--- TROUBLESHOOTING.md ---\n" + f.read())
    except Exception as e:
        print(f"Warning: Could not read documentation for chatbot context: {e}")

    return "\n".join(docs)


def get_chat_response(prompt: str) -> str:
    """
    Stateless function to generate a chat response based on the user's prompt.
    Returns the response or an error message if the API key is not configured.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return "I am unable to answer right now because the GEMINI_API_KEY environment variable is not configured. The site administrator needs to set this up."

    try:
        client = genai.Client(api_key=api_key)
        system_instruction = get_system_prompt()

        # We use gemini-2.5-flash as it is extremely fast, capable, and has a generous free tier
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.2,  # Low temperature for more factual, doc-based answers
            ),
        )
        return response.text
    except Exception as e:
        print(f"Chatbot Error: {e}")
        return "I'm sorry, I encountered an internal error while trying to generate a response. Please try again later."
