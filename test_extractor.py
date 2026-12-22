from core.extractor import (
    extract_action_items,
    extract_key_decisions,
    extract_questions
)
import time

transcript = """
Alice: We need to complete the frontend by Friday.
Bob: I will handle the frontend development.
Alice: We decided to use MongoDB for the database.
Bob: Should we deploy on AWS or Railway? We haven't decided yet.
"""

if __name__ == "__main__":
    functions = [
        ("ACTION ITEMS", extract_action_items),
        ("KEY DECISIONS", extract_key_decisions),
        ("OPEN QUESTIONS", extract_questions),
    ]

    for title, function in functions:
        print(f"\n--- {title} ---")
        start = time.time()
        try:
            result = function(transcript)
            print(result)
            print(f"Time taken: {time.time() - start:.2f} seconds")
        except Exception as e:
            print("Error:", e)
