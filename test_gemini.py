
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


if __name__ == "__main__":
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in .env")

    print("API key loaded. Connecting to Gemini...")
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0.2,
        timeout=60,
    )
    try:
        response = llm.invoke("Explain RAG in two sentences.")
        print("\nGemini response:")
        print(response.content)
    except Exception as exc:
        raise RuntimeError(
            "Could not connect to Gemini. Check internet/DNS, firewall or proxy settings."
        ) from exc
