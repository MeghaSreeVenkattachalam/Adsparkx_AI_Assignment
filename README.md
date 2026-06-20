# Adsparkx Persona-Adaptive Customer Support Agent

## Project Overview

The Adsparkx Persona-Adaptive Customer Support Agent is an AI-powered customer support system built using Python, Google Gemini, ChromaDB, and Retrieval-Augmented Generation (RAG).

The system automatically:

* Detects the customer's communication persona.
* Retrieves relevant information from a support knowledge base.
* Generates persona-specific responses.
* Escalates sensitive or unresolved issues to a human support representative.
* Produces structured handoff summaries for human agents.

The project demonstrates practical applications of Large Language Models (LLMs), RAG pipelines, prompt engineering, vector databases, and human-in-the-loop AI systems.

---

# Features

## Persona Detection

The system automatically classifies customers into one of three personas.

### Technical Expert

Characteristics:

* Uses technical terminology.
* Requests API details and configurations.
* Prefers detailed troubleshooting.
* Wants root cause analysis.

Response Style:

* Technical
* Detailed
* Step-by-step
* Diagnostic

---

### Frustrated User

Characteristics:

* Emotional language.
* Urgent requests.
* Repeated complaints.

Response Style:

* Empathetic
* Simple language
* Reassuring
* Action-oriented

---

### Business Executive

Characteristics:

* Outcome-focused.
* Interested in operational impact.
* Prefers concise communication.

Response Style:

* Professional
* Concise
* Business-focused
* Resolution-oriented

---

# Retrieval-Augmented Generation (RAG)

The project implements a complete RAG pipeline.

## Document Loading

Supports:

* TXT
* Markdown
* PDF

## Document Chunking

Documents are split using Recursive Character Text Splitting.

Chunking improves retrieval quality while preserving document context.

## Embeddings

The project uses Google's embedding model:

```
gemini-embedding-001
```

to convert document chunks into semantic vectors.

## Vector Database

Embeddings are stored inside a persistent ChromaDB database.

Each stored chunk contains:

* Source document
* Chunk metadata
* Section information

## Retrieval

When a user submits a query:

1. The query is embedded.
2. ChromaDB performs semantic similarity search.
3. Top-K relevant chunks are retrieved.
4. Retrieved context is passed to Gemini for response generation.

---

# Adaptive Response Generation

The support agent generates responses based only on retrieved knowledge base documents.

This ensures:

* Grounded responses
* Reduced hallucinations
* Context-aware answers

Response style automatically adapts to the detected customer persona.

---

# Human Escalation

The system escalates conversations when:

* Billing issues occur.
* Refund requests are made.
* Sensitive account issues arise.
* Documentation cannot fully resolve the problem.
* Human intervention is recommended.

A structured handoff summary is generated for support staff.

---

# Example Human Handoff

```json
{
  "persona": "Frustrated User",
  "issue": "Duplicate billing charges",
  "documents_used": [
    "billing_policy.txt",
    "refund_policy.md"
  ],
  "attempted_steps": [
    "Knowledge base search",
    "AI response generation"
  ],
  "recommendation": "Escalate to human support representative."
}
```

---

# Tech Stack

| Technology       | Version              | Purpose               |
| ---------------- | -------------------- | --------------------- |
| Python           | 3.12                 | Backend               |
| Google Gemini    | 2.5 Flash            | LLM                   |
| Gemini Embedding | gemini-embedding-001 | Embeddings            |
| ChromaDB         | 1.5.9                | Vector Database       |
| LangChain        | 1.3.10               | Document Chunking     |
| PyPDF            | 6.13.3               | PDF Processing        |
| Python-dotenv    | 1.2.2                | Environment Variables |

---

# Project Structure

```
Adsparkx_AI_Assignment/

├── data/
│   ├── account_lock.txt
│   ├── api_troubleshooting.md
│   ├── billing_policy.txt
│   ├── database_errors.txt
│   ├── login_guide.txt
│   ├── password_reset_guide.pdf
│   ├── password_reset_guide.txt
│   ├── refund_policy.md
│   ├── subscription_management.txt
│   ├── system_status.md
│   └── two_factor_auth.md
│
├── src/
│   ├── __init__.py
│   ├── classifier.py
│   ├── rag_pipeline.py
│   ├── chunker.py
│   ├── vector_store.py
│   ├── generator.py
│   ├── config.py
│   ├── escalator.py
│   └── handoff.py
│
├── chroma_db/
├── app.py
├── requirements.txt
├── README.md
├── .env
└── test_generator.py
```

---

# Architecture

```
User Query
    |
    V
Persona Detection
    |
    V
Knowledge Base Retrieval
    |
    V
Adaptive Response Generation
    |
    V
Escalation Check
    |
    +---------> Human Handoff
    |
    V
Final Response
```

---

# Persona Detection Strategy

Google Gemini analyzes incoming customer messages and classifies them into one of three personas.

Classification considers:

* Vocabulary
* Emotional tone
* Technical terminology
* Business impact language
* Communication style

Supported personas:

* Technical Expert
* Frustrated User
* Business Executive

---

# RAG Pipeline Design

## Step 1

Load customer support documents.

Supported formats:

* TXT
* Markdown
* PDF

## Step 2

Split documents into chunks using Recursive Character Text Splitter.

## Step 3

Generate semantic embeddings using Gemini Embedding API.

## Step 4

Store embeddings and metadata inside ChromaDB.

## Step 5

Retrieve Top-K relevant chunks using semantic similarity search.

## Step 6

Provide retrieved context to Gemini for grounded response generation.

---

# Escalation Logic

The system escalates conversations when:

* Billing issues are detected.
* Refund requests occur.
* Sensitive account problems arise.
* Documentation is insufficient.
* Human intervention is required.

Escalation produces a structured handoff JSON.

---

# Setup Instructions

## Clone Repository

```
git clone <repository_url>
```

## Create Virtual Environment

```
python -m venv venv
```

## Activate Environment

Windows:

```
venv\Scripts\activate
```

## Install Dependencies

```
pip install -r requirements.txt
```

## Create Environment File

Create a `.env` file:

```
GEMINI_API_KEY=your_api_key
```

## Build Vector Database

```
python src/vector_store.py
```

## Run Application

```
python app.py
```

---

# Environment Variables

Required:

```
GEMINI_API_KEY=your_google_gemini_api_key
```

---

# Example Queries

## Frustrated User

```
I've tried everything and nothing works!
```

---

## Technical Expert

```
What are your API authentication requirements?
```

---

## Business Executive

```
Our operations are affected. When will this issue be resolved?
```

---

## Billing Escalation

```
My billing statement has duplicate charges and I want a refund.
```

---

## Password Reset

```
How do I reset my password?
```

---

# Knowledge Base

The support knowledge base includes:

* Account Lock
* API Troubleshooting
* Billing Policy
* Database Errors
* Login Guide
* Password Reset Guide
* Refund Policy
* Subscription Management
* System Status
* Two Factor Authentication

The project includes both text documents and a PDF support guide.

---

# Known Limitations

* Gemini API may occasionally return temporary 503 errors during high demand.
* Multi-turn conversation memory is not implemented.
* Retrieval confidence scoring can be further improved.
* Streamlit interface is not currently implemented.

---

# Future Improvements

Potential enhancements include:

* Streamlit Web UI
* Multi-turn conversation memory
* Sentiment tracking
* LangGraph workflow
* Confidence scoring
* Feedback collection
* Analytics dashboard
* Human approval workflow

---

# Sample Assignment Workflow

```
User Message
      |
      V
Persona Detection
      |
      V
RAG Retrieval
      |
      V
Adaptive Response
      |
      V
Escalation Check
      |
      +------> Human Handoff
      |
      V
Final Response
```

---

# Author

**Megha Sree V**

**Adsparkx AI Engineering Internship Assignment**

Built using Python, Google Gemini, ChromaDB, and Retrieval-Augmented Generation (RAG).
