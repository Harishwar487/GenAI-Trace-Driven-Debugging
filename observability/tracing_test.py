
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

from langsmith import traceable


# ==========================================
# 1. CREATE A TRACED FUNCTION
# ==========================================

@traceable(name="LangSmith Connection Test")
def test_tracing():

    question = "What is Generative AI?"

    print("Question:", question)

    answer = (
        "Generative AI is artificial intelligence "
        "that can create new content."
    )

    print("Answer:", answer)

    return answer


# ==========================================
# 2. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("\nStarting LangSmith tracing test...")

    result = test_tracing()

    print("\nReturned result:", result)

    print("\nTracing test executed!")
