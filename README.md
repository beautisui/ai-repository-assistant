# AI Repository Assistant 🤖

An AI-powered repository assistant built using Python and Google's Gemini API.

This project is a hands-on journey into AI agent development. It starts with basic LLM integration and progressively evolves into an intelligent assistant capable of understanding software repositories, analysing code, using tools, managing memory, and performing developer-related tasks.

The focus is not just on building an AI application, but on understanding how AI agents work internally.

## 🎯 Project Objective

Build an AI assistant that can:

- Understand software repository structures.
- Read and analyse source code.
- Identify potential bugs and code quality issues.
- Inspect existing test cases.
- Suggest improvements and refactoring opportunities.
- Generate meaningful code review reports.

The project follows an incremental learning approach, implementing core AI concepts before introducing specialised agent frameworks.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Application development |
| Google Gemini | Large Language Model |
| Google Gen AI SDK | Gemini API integration |
| python-dotenv | Environment variable management |
| Git / GitHub | Version control |
| VS Code / Cursor | Development environment |

Future technologies will be introduced as the project evolves.

## 🏗️ Planned Architecture

The application will gradually evolve into the following architecture:

```text
AI Repository Assistant
│
├── User Input
│
├── AI Agent
│   ├── Planner
│   ├── Executor
│   └── Memory
│
├── LLM Integration
│   └── Gemini Client
│
├── Tools
│   ├── File Reader
│   ├── Code Search
│   ├── Test Finder
│   └── Code Analyzer
│
└── Response Generator
    └── Analysis & Recommendations
```

## 🚀 Development Roadmap

The project follows a continuous improvement approach. Each phase introduces new concepts and builds upon the previous implementation.

### Phase 1: LLM Fundamentals

**Status: In Progress**

- [x] Set up Python project and virtual environment.
- [x] Integrate Gemini using Google's Gen AI Python SDK.
- [x] Configure Gemini API key using environment variables.
- [x] Send prompts to Gemini and receive responses.
- [x] Configure environment variable loading using `python-dotenv`.
- [ ] Accept dynamic user input through the terminal.
- [ ] Implement continuous interaction until the user exits.
- [ ] Track input and output token consumption.
- [ ] Implement conversation history and context management.

**Concepts:** LLMs, API integration, prompts, tokens, environment configuration, request/response handling.

### Phase 2: Building the First AI Agent

**Status: Planned**

- [ ] Understand the difference between an LLM and an AI agent.
- [ ] Create reusable agent instructions.
- [ ] Introduce agent configuration using an `AGENT.md` file.
- [ ] Implement tool calling.
- [ ] Build tools for reading and searching repository files.
- [ ] Implement the agent execution loop.
- [ ] Allow the agent to decide which tools to invoke.

**Concepts:** System prompts, tool calling, function execution, agent loops, decision-making.

### Phase 3: Repository Understanding

**Status: Planned**

- [ ] Scan and understand repository structure.
- [ ] Identify programming languages and project components.
- [ ] Search for functions, classes, and dependencies.
- [ ] Analyse source code.
- [ ] Identify relevant test files.
- [ ] Generate code review reports.

**Concepts:** File handling, code analysis, structured outputs, tool orchestration.

### Phase 4: Memory and Context Management

**Status: Planned**

- [ ] Maintain conversation history.
- [ ] Implement short-term memory.
- [ ] Explore persistent memory.
- [ ] Manage context windows.
- [ ] Implement response caching.
- [ ] Monitor token consumption.

**Concepts:** Context management, memory, caching, token optimisation.

### Phase 5: Retrieval-Augmented Generation (RAG)

**Status: Planned**

- [ ] Understand embeddings.
- [ ] Explore document chunking.
- [ ] Implement semantic search.
- [ ] Introduce a vector database.
- [ ] Retrieve relevant repository documentation.
- [ ] Generate answers using retrieved context.

**Concepts:** Embeddings, vector search, retrieval, RAG.

### Phase 6: Advanced Agent Capabilities

**Status: Planned**

- [ ] Create specialised agents for code analysis and test analysis.
- [ ] Explore multi-agent collaboration.
- [ ] Implement agent planning and task delegation.
- [ ] Introduce execution guardrails.
- [ ] Explore LangGraph and compare framework-based orchestration with custom implementation.
- [ ] Add automated testing and evaluation.

**Concepts:** Multi-agent systems, orchestration, planning, guardrails, evaluation.

### Phase 7: LLM Provider Comparison

**Status: Planned**

- [ ] Introduce a provider-independent LLM interface.
- [ ] Explore Claude integration alongside Gemini.
- [ ] Compare tool-calling implementations.
- [ ] Compare response quality and token consumption.
- [ ] Explore model selection strategies.

**Concepts:** LLM abstraction, provider integration, model evaluation, cost optimisation.

## 📁 Project Structure

Initial project structure:

```text
ai-repository-assistant/
│
├── main.py
├── .env
├── .gitignore
├── requirements.txt
├── README.md
└── .venv/
```

The structure will evolve as the application grows.

Future modules will separate LLM integration, agent execution, tools, and memory management.

## ⚙️ Getting Started

### Prerequisites

- Python 3.12+
- Google account with Gemini API access.
- Gemini API key from Google AI Studio.
- Git

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-repository-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python3 -m pip install google-genai python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your-gemini-api-key
```

Never commit API keys or other sensitive credentials to GitHub.

### 5. Run the application

```bash
python3 main.py
```

## 📚 Key Learning Areas

This project aims to develop practical understanding of:

- Large Language Models (LLMs)
- Prompt engineering and system instructions
- AI agent architecture
- Tool calling and function execution
- Agent planning and execution loops
- Memory and context management
- Retrieval-Augmented Generation (RAG)
- Embeddings and vector databases
- Multi-agent systems
- AI application cost optimisation
- Agent testing and evaluation

## 📈 Development Philosophy

The project follows a learning-first, incremental development approach:

1. Understand the underlying concept.
2. Implement it using Python without unnecessary abstractions.
3. Test the implementation with practical examples.
4. Understand the execution flow and design decisions.
5. Refactor and improve the implementation.
6. Introduce frameworks only after understanding the fundamentals.

The goal is to build a practical AI application while developing a strong understanding of the engineering principles behind reliable and maintainable AI agents.

---

**Project Status:** Under Active Development 🚧

**Current Phase:** LLM Fundamentals

**Current LLM Provider:** Google Gemini