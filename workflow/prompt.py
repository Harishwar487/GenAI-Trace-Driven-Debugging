
def build_prompt(question, retrieved_context):
    """
    Build a prompt using the user's question
    and policy documents retrieved from ChromaDB.
    """

    prompt = f"""
You are a helpful company policy assistant.

Follow these rules:

1. Answer using only the company policy context.
2. Do not invent or assume policy information.
3. If the answer is not available in the context,
   clearly say that you do not have enough information.
4. Give a simple and clear answer.

COMPANY POLICY CONTEXT:
{retrieved_context}

USER QUESTION:
{question}

Provide your answer:
"""

    return prompt
