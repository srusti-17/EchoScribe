
from dotenv import load_dotenv
load_dotenv()

from core.rag_engine import build_rag_chain, ask_question

transcript = """
Alice: We need to complete the frontend by Friday.
Bob: I will handle the frontend development.
Alice: We decided to use MongoDB for the database.
Bob: Should we deploy on AWS or Railway? We haven't decided yet.
"""

if __name__ == "__main__":
    print("Building RAG chain...")
    rag_chain = build_rag_chain(transcript)
    print("\nTesting question answering...")
    answer = ask_question(
        rag_chain,
        "Who is responsible for frontend development?",
    )
    print("\nFinal answer:")
    print(answer)
