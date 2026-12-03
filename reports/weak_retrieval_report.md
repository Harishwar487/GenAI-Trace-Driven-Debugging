
# Root Cause Report 2: Weak Retrieval Failure

## 1. Failure Description

The RAG application retrieved irrelevant policy documents because the retrieval function used an incorrect, fixed search query.

For example, when the user asked about the laptop warranty, the system searched for "laptop refund policy".

## 2. Failure Location

Component: Policy Document Retrieval

File: workflow/rag_pipeline.py

Function: retrieve_documents()

## 3. Trace Evidence

During the injected failure:

- User question: How long is the laptop warranty?
- Actual retrieval query: laptop refund policy
- First retrieved document: Laptop Refund Policy
- Second retrieved document: Laptop Warranty Policy

The annual leave question also returned unrelated refund and warranty documents.

## 4. Root Cause

The retrieval function used a hardcoded search query instead of the actual user question.

## 5. Corrective Action

Replaced the hardcoded query with the original question:

results = search_policy(
    question,
    number_of_results=2
)

## 6. Verification

After applying the fix:

- Refund question retrieved the current refund policy first.
- Warranty question retrieved the warranty policy first.
- Annual leave question retrieved the leave policy first.
- Gemini generated the expected answers.

## 7. Final Status

SUCCESS - Weak retrieval failure identified and fixed.
## 8. LangSmith Trace Evidence

The LangSmith trace showed:

Input:
How long is the laptop warranty?

Retrieved documents:

1. Laptop Refund Policy - Version 1 (Old).
2. Laptop Warranty Policy - 2-year warranty.

The unrelated refund policy appeared before the relevant
warranty policy.

This confirmed that the retrieval component was using an
incorrect search query.

After the correction, the actual user question was passed
to the search function.