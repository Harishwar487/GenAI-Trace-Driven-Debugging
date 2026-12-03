
# Root Cause Report 1: Stale Context Failure

## 1. Failure Description

The RAG application retrieved an outdated laptop refund policy along with the current policy.

The outdated policy allowed refunds within 15 days, while the current policy allows refunds within 30 days.

## 2. Failure Location

Component: ChromaDB Retrieval

File: retrieval/retriever.py

Function: search_policy()

## 3. Trace Evidence

Before the fix, the retrieval results contained:

- Policy Version 1: 15-day refund period (outdated).
- Policy Version 2: 30-day refund period (current).

Both documents were included in the retrieved context.

## 4. Root Cause

The retrieval query did not filter documents based on their policy status.

As a result, outdated policy information was included in the context sent to Gemini.

## 5. Corrective Action

Added a metadata filter to the ChromaDB query:

where={"status": "current"}

This ensures that only current policy documents are retrieved.

## 6. Verification

After applying the fix:

- Only the current 30-day refund policy was retrieved.
- The outdated 15-day policy was excluded.
- Gemini generated the correct answer.

## 7. Final Status

SUCCESS - Stale context failure identified and fixed.
## 8. LangSmith Trace Evidence

The LangSmith trace showed that the Policy Document Retrieval
span returned two documents:

1. Version 2 (Current): 30-day refund period.
2. Version 1 (Old): 15-day refund period.

This confirms that outdated information entered the retrieved
context before the metadata filter was implemented.

The retrieval span was inspected in LangSmith.