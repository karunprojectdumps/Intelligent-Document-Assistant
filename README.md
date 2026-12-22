# Intelligent Document Assistant Using Multi-Agent RAG

## 1. Project Overview

The **Intelligent Document Assistant using Multi-Agent RAG** is an AI-powered application that allows users to upload PDF documents and ask questions based on their content.

The system uses Retrieval-Augmented Generation (RAG) combined with a Multi-Agent Architecture to retrieve relevant information from uploaded documents, generate accurate answers, and validate the generated responses.

Instead of depending entirely on an LLM's pre-trained knowledge, the application retrieves relevant information from the uploaded documents and uses that information to generate context-aware answers.

The project uses locally running AI models through Ollama, reducing dependency on paid cloud-based AI APIs.

## 2. Problem Statement

Reading and searching through large PDF documents manually can be time-consuming and difficult.

Traditional keyword-based search systems cannot understand the context or meaning behind user questions.

This project addresses these challenges by developing an intelligent document assistant that:

- Understands natural-language questions.
- Extracts information from PDF documents.
- Retrieves relevant document sections.
- Generates context-based answers.
- Validates answers before displaying them.
- Provides source document and page information.

## 3. Objectives

1. Develop an intelligent PDF question-answering system.
2. Implement Retrieval-Augmented Generation (RAG).
3. Integrate multiple AI agents to perform different tasks.
4. Use local embedding models for document processing.
5. Store document embeddings in a FAISS vector database.
6. Generate responses using locally hosted LLMs.
7. Improve answer reliability through validation.
8. Build a simple and interactive user interface.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| LangChain | RAG pipeline and LLM integration |
| LangGraph | Agent workflow orchestration |
| Hugging Face | Local embedding model |
| Sentence Transformers | Text embeddings |
| FAISS | Vector database |
| Ollama | Running local LLMs |
| Llama 3.2:3B | Answer generation and validation |
| PyPDF | PDF document extraction |
| Streamlit | User interface |

### Embedding Model

Model: `sentence-transformers/all-MiniLM-L6-v2`

This model converts text into numerical vectors of 384 dimensions. These vectors help the system identify semantically similar content.

### Language Model

Model: `llama3.2:3b`

The model runs locally through Ollama and is responsible for generating answers using the retrieved document context.

## 5. System Architecture

The project follows a Multi-Agent RAG architecture.

flowchart TD
    A["User"] --> B["Streamlit UI"]
    B --> C["Orchestrator Agent"]

    C --> D["Retriever Agent"]
    D --> E["FAISS Vector Database"]
    E --> D

    D --> F["Answer Generation Agent"]
    F --> G["Ollama LLM"]

    G --> H["Validator Agent"]
    H --> I{"Is Answer Valid?"}

    I -->|Yes| J["Final Answer"]
    I -->|No| C

    J --> K["Display Answer with Sources"]


### Main Workflow

User Question → Orchestrator Agent → Retriever Agent → Answer Generation Agent → Validator Agent → Final Answer

### Agent Responsibilities

**1. Orchestrator Agent**

- Acts as the central controller of the system.
- Receives user questions.
- Coordinates the execution of other agents.
- Manages the workflow between agents.
- Handles validation and retry decisions.

**2. Retriever Agent**

- Receives the user's question.
- Converts the question into an embedding.
- Searches the FAISS vector database.
- Retrieves the top 3 relevant document chunks.
- Provides relevant context to the answer generation agent.

**3. Answer Generation Agent**

- Receives the retrieved document context.
- Uses the Ollama LLM to generate an answer.
- Generates responses based on the available document information.
- Avoids answering beyond the provided context.

**4. Validator Agent**

- Checks whether the generated answer is supported by the retrieved context.
- Identifies unsupported or irrelevant responses.
- Determines whether the answer needs to be regenerated.
- Sends the validation result back to the orchestrator.

The system allows up to two retry attempts when an answer does not pass validation.

## 6. Working Process

### Step 1: Document Upload

Users upload PDF documents through the Streamlit interface.

Example documents:
- aws.pdf
- java.pdf

### Step 2: Document Loading

PyPDF is used to extract text from uploaded PDF documents.

The extracted text is converted into document objects containing page and source metadata.

### Step 3: Text Chunking

Large documents are divided into smaller text sections.

Configuration:
- Chunk size: 500 characters
- Chunk overlap: 50 characters

Chunking improves retrieval efficiency and helps the system identify relevant information.

### Step 4: Embedding Generation

The Hugging Face embedding model converts each text chunk into a numerical vector.

These embeddings represent the semantic meaning of the text.

### Step 5: Vector Storage

FAISS stores the generated embeddings and enables similarity-based searches.

When a user asks a question, the system searches for the most relevant document chunks.

### Step 6: Information Retrieval

The Retriever Agent searches the FAISS vector database and retrieves the top 3 matching chunks.

### Step 7: Answer Generation

The Answer Generation Agent sends the retrieved context and user question to the locally running Llama 3.2:3B model through Ollama.

The LLM generates an answer using the retrieved information.

### Step 8: Answer Validation

The Validator Agent checks the generated response against the retrieved document context.

If the response is not sufficiently supported, the orchestrator can initiate another generation attempt, up to the configured retry limit.

### Step 9: Display Final Answer

The final answer is displayed through the Streamlit interface along with source document and page information.

## 7. Project Folder Structure

```text
Intelligent-Document-Assistant/
│
├── agents/
│   ├── orchestrator.py
│   ├── retriever_agent.py
│   ├── answer_agent.py
│   └── validator_agent.py
│
├── rag/
│   ├── document_loader.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── answer_generator.py
│
├── documents/
│   ├── aws.pdf
│   └── java.pdf
│
├── vector_db/
│
├── app.py
├── requirements.txt
└── README.md
```

## 8. Installation and Setup

### Prerequisites

- Python 3.10 or above
- Ollama
- Git
- VS Code or another Python IDE

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Intelligent-Document-Assistant
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the Ollama Model

```bash
ollama pull llama3.2:3b
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 9. Key Features

- PDF document upload.
- Intelligent document processing.
- Automatic text chunking.
- Local embedding generation.
- Semantic search using FAISS.
- Multi-agent coordination.
- Context-based answer generation.
- Answer validation.
- Automatic retry mechanism.
- Source document and page references.
- Local LLM execution using Ollama.

## 10. Advantages

1. Reduces manual document-reading time.
2. Provides context-aware answers.
3. Uses locally hosted AI models.
4. Reduces dependency on paid embedding APIs.
5. Separates tasks among specialized agents.
6. Improves answer reliability through validation.
7. Supports multiple PDF documents.

## 11. Limitations

- Answer quality depends on document quality.
- Large documents may require additional processing time.
- Local model performance depends on available system resources.
- Retrieval accuracy depends on chunking and embedding quality.
- The system is currently designed around PDF document processing.

## 12. Future Enhancements

- Support DOCX, TXT, and other document formats.
- Add conversational memory.
- Implement more advanced agent coordination.
- Add document summarization.
- Support multiple languages.
- Improve retrieval using hybrid search.
- Add authentication and user management.
- Deploy the application on a cloud platform.

## 13. Conclusion

The Intelligent Document Assistant using Multi-Agent RAG demonstrates how Retrieval-Augmented Generation and multi-agent systems can work together to build an intelligent document question-answering application.

By combining LangChain, LangGraph, Hugging Face embeddings, FAISS, and Ollama, the system provides a locally powered approach to extracting information and generating answers from PDF documents.

The project demonstrates practical applications of Generative AI, semantic search, vector databases, LLM integration, and AI agent orchestration.
