
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from langsmith import traceable

from retrieval.retriever import (
    build_vector_database,
    search_policy
)

from workflow.prompt import build_prompt


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

model_name = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing!")


# ==========================================
# 2. CONNECT TO GEMINI
# ==========================================

client = genai.Client(api_key=api_key)


# ==========================================
# 3. TRACE RETRIEVAL
# ==========================================

@traceable(name="Policy Document Retrieval")
def retrieve_documents(question):

    results = search_policy(
        question,
        number_of_results=2
    )

    documents = results["documents"][0]

    return documents


# ==========================================
# 4. TRACE PROMPT BUILDING
# ==========================================

@traceable(name="Prompt Construction")
def prepare_prompt(question, documents):

    retrieved_context = "\n\n".join(documents)

    prompt = build_prompt(
        question,
        retrieved_context
    )

    return prompt


# ==========================================
# 5. TRACE GEMINI API CALL
# ==========================================

@traceable(name="Gemini Model Generation")
def generate_answer(prompt):

    response = client.models.generate_content(
        model=model_name,
        contents=prompt
    )

    return response.text


# ==========================================
# 6. TRACE COMPLETE RAG WORKFLOW
# ==========================================

@traceable(name="Complete RAG Pipeline")
def ask_policy_question(question):

    print("\n========== USER QUESTION ==========")
    print(question)

    # Step 1: Retrieve documents
    documents = retrieve_documents(question)

    if not documents:
        print("\nNo relevant policy documents found.")
        return "No relevant policy documents found."

    # Step 2: Build prompt
    prompt = prepare_prompt(
        question,
        documents
    )

    # Step 3: Generate answer
    answer = generate_answer(prompt)

    # Step 4: Display answer
    print("\n========== GEMINI ANSWER ==========")
    print(answer)

    return answer


# ==========================================
# 7. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    print("\nBuilding policy vector database...")

    build_vector_database()

    test_questions = [
        "What is the laptop refund period?",
        "How long is the laptop warranty?",
        "How many annual leaves do employees get?"
    ]

    for question in test_questions:

        ask_policy_question(question)

        print("\n" + "=" * 60)
