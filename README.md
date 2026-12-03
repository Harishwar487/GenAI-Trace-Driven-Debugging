
# Module 5 - Trace-Driven Debugging Lab

## Project Overview

This project demonstrates how to debug and monitor Generative AI applications using end-to-end tracing and observability.

The project uses a Retrieval-Augmented Generation (RAG) pipeline to answer questions based on company policy documents.

LangSmith is integrated to trace workflow execution, inspect individual steps, and identify the root causes of failures.

## Objectives

- Understand traces and spans.
- Monitor end-to-end AI workflow execution.
- Identify the first failing step in an AI workflow.
- Diagnose retrieval, context, and tool input failures.
- Apply corrective actions and verify the results.
- Prepare root-cause analysis reports.

## Technologies Used

- Python
- Google Gemini API
- LangSmith
- ChromaDB
- Sentence Transformers
- Vector Search
- FastAPI (if applicable to future integration)

## Project Structure

```text
Module_5_Trace_Driven_Debugging_Lab/
│
├── data/
│   └── policies/
│       ├── refund_policy.json
│       ├── warranty_policy.json
│       └── leave_policy.json
│
├── retrieval/
│   ├── embeddings.py
│   └── retriever.py
│
├── workflow/
│   ├── prompt.py
│   ├── rag_pipeline.py
│   ├── gemini_test.py
│   └── policy_tool.py
│
├── observability/
│   └── tracing_test.py
│
├── failures/
│
├── reports/
│   ├── stale_context_report.md
│   ├── weak_retrieval_report.md
│   └── malformed_tool_input_report.md
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Main Features

### 1. RAG Pipeline

- Loads company policy documents.
- Generates embeddings.
- Stores documents in ChromaDB.
- Retrieves relevant policy information.
- Generates answers using Google Gemini.

### 2. LangSmith Tracing

- Tracks complete workflow execution.
- Records retrieval operations.
- Records prompt construction.
- Records Gemini model generation.
- Helps inspect inputs, outputs, and execution time.

### 3. Failure Diagnosis

Three failures were deliberately introduced and diagnosed.

#### Stale Context Failure
Problem: Old and current policy versions were retrieved together.

Solution: Applied metadata filtering to retrieve only current policy documents.

#### Weak Retrieval Failure
Problem: An incorrect hardcoded retrieval query returned irrelevant documents.

Solution: Restored dynamic retrieval using the actual user question.

#### Malformed Tool Input Failure
Problem: An invalid date format caused the refund eligibility tool to reject the input.

Solution: Added date validation and clear error handling.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project

```bash
cd Module_5_Trace_Driven_Debugging_Lab
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root.

Add your own API keys and configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=Module_5_Trace_Driven_Debugging_Lab
```

Never share your actual API keys publicly.

## Running the Project

Run the RAG pipeline:

```bash
python -m workflow.rag_pipeline
```

Test the Gemini connection:

```bash
python -m workflow.gemini_test
```

Test LangSmith tracing:

```bash
python -m observability.tracing_test
```

Run the refund eligibility tool:

```bash
python -m workflow.policy_tool
```

## Root Cause Reports

The `reports/` directory contains detailed reports for:

1. Stale Context Failure
2. Weak Retrieval Failure
3. Malformed Tool Input Failure

Each report documents the failure, trace evidence, root cause, corrective action, and verification.

## Observability

LangSmith is used to inspect the execution traces of the RAG pipeline.

Project name:

`Module_5_Trace_Driven_Debugging_Lab`

## Learning Outcome

This project demonstrates how trace-driven debugging helps identify the actual source of failures in Generative AI workflows instead of correcting only the final AI response.
