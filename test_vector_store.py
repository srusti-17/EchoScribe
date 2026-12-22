
from core.vector_store import build_vector_store, get_retriever

transcript = """
Alice: We need to complete the frontend by Friday.
Bob: I will handle the frontend development.
Alice: We decided to use MongoDB for the database.
Bob: Should we deploy on AWS or Railway?
"""

if __name__ == "__main__":
    print("Building vector store...")
    vector_store = build_vector_store(transcript)
    print("\nRetrieving relevant transcript chunks...")
    retriever = get_retriever(vector_store, k=2)
    results = retriever.invoke("Who is responsible for frontend development?")
    for i, doc in enumerate(results, 1):
        print(f"\nChunk {i}:")
        print(doc.page_content)
    print("\nVector store test completed!")
