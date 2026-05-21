# LangChain Starter Project

A beginner-friendly project to get started with LangChain by building real AI applications step by step.

This repository contains:

- Basic LangChain workflow
- Prompt chaining
- Runnable pipelines
- LangChain agents with tools
- Retrieval-Augmented Generation (RAG)
- Vector databases using FAISS
- OpenAI integrations
- Streamlit UI integration

The goal of this project is simple:

> Learn LangChain by building practical mini-projects.

---

# Projects Included

## 1. LangChain Basics (Restaurant Name Generator)

A simple Streamlit app that generates:
- A restaurant name
- Matching menu items

### Concepts Covered
- PromptTemplate
- ChatOpenAI
- StrOutputParser
- RunnablePassthrough
- RunnableLambda
- LangChain chaining

### Run the App

```bash
streamlit run rng_main.py
```

## 2. LangChain Agent (AI Travel Assistant)

A multi-tool AI assistant built using LangChain agents and tool calling.

The assistant can:
- Fetch current weather
- Show 7-day forecasts
- Recommend clothing based on temperature
- Convert currencies
- Handle natural language travel-related questions

Unlike simple deterministic apps, this project demonstrates a real use case for agents where the LLM dynamically decides:
- which tool to use
- when to use it
- whether multiple tools are required

### Concepts Covered

- LangChain Agents
- Tool Calling
- Multi-tool orchestration
- External API integration
- Prompt engineering
- Natural language interaction

### Tools Used

- Open-Meteo API (Weather + Forecast)
- Frankfurter API (Currency Conversion)

### Run the App

```bash
python3 agent_main.py
```

## 3. RAG Application (Retrieval-Augmented Generation)

A simple RAG implementation using:

- OpenAI embeddings
- FAISS vector store
- Document chunking
- Retrieval pipelines

The application:

- Loads a text document
- Splits it into chunks
- Stores embeddings in FAISS
- Retrieves relevant context
- Answers questions using only retrieved information

Concepts Covered
- RAG architecture
- Embeddings
- Vector databases
- Retrieval pipelines
- Context injection
- Prompt engineering

Run the App
```bash
python3 rag_main.py
```

# Tech Stack
- Python
- LangChain
- OpenAI API
- Streamlit
- FAISS
- Open-Meteo API
- Frankfurter API

# Project Structure
```bash
.
├── .venv
├── requirements.txt
├── Restaurant Name Generator.ipynb
├── rng_main.py
├── rng_langchain_helper.py
├── agent_main.py
├── rag_main.py
├── rag_data.txt
├── secret_key.py
└── README.md
```

# Setup Instructions
## 1. Clone the Repository

```bash
git clone https://github.com/kanubir/langchain-tutorial.git
cd langchain-tutorial
```

## 2. Create Virtual Environment
## Windows
```bash
python3 -m venv .venv
.venv\Scripts\activate
```
## macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 4. Add OpenAI API Key

Create a file named:
```bash
secret_key.py
```

Add:
```bash
openai_api_key = "YOUR_OPENAI_API_KEY"
```

## What You Will Learn

By going through this repository, you will understand:

- How LLM applications are structured
- How prompts flow through chains
- How agents use tools
- How retrieval works in RAG systems
- How embeddings and vector stores work
- How to build AI apps with real-world architecture

## Recommended Learning Path

If you are starting with LangChain, follow this order:

1. Restaurant Name Generator
2. Weather Agent
3. RAG Application

## Learning Resources

These are great resources to learn LangChain and AI application development:

[LangChain Docs](https://docs.langchain.com/)

[CodeBasics](https://www.youtube.com/@codebasics)

[Simplilearn](https://www.youtube.com/@SimplilearnOfficial)

## Future Improvements

Possible extensions for this project:

- Add memory to agents
- Use PDF loaders
- Add persistent vector databases
- Deploy using Streamlit Cloud or Docker
- Add chat UI

## Who Is This Project For?

This repository is ideal for:

- Beginners starting with LangChain
- Developers exploring AI engineering
- Students learning RAG systems
- Anyone wanting hands-on AI projects

## Contributing

Feel free to fork the project, improve it, and experiment with your own ideas.
