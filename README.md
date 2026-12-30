# AI Repository Assistant 🤖

An AI-powered repository assistant built with Python and Claude. The goal of this project is to explore and understand AI agent development by progressively implementing LLM integration, tool calling, memory, code analysis, and agent orchestration.

Rather than relying on agent frameworks from the beginning, this project starts with the fundamentals and gradually builds towards a functional AI agent.

## 🎯 Project Objective

Build an AI assistant that can understand a software repository, analyse source code, identify potential issues, inspect test coverage, and provide actionable recommendations.

The primary objective is to understand how AI agents work internally, including how they interact with LLMs, make decisions, invoke tools, and manage context.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend and agent implementation |
| Claude (Anthropic) | Large Language Model |
| Anthropic Python SDK | LLM API integration |
| Git / GitHub | Version control |
| VS Code / Cursor | Development environment |

Additional technologies such as LangGraph, vector databases, and embeddings will be explored as the project evolves.

## 🏗️ Project Architecture

The planned architecture will progressively evolve into:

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
│   └── Claude API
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

This project follows an incremental development approach. Each phase introduces a new AI concept and builds upon the previous implementation.

### Phase 1: LLM Fundamentals

**Status: In Progress**

- [x] Set up Python project and virtual environment.
- [x] Integrate Claude using the Anthropic Python SDK.
- [x] Send prompts to Claude and receive responses.
- [x] Configure API gateway compatibility.
- [ ] Accept dynamic user input from the terminal.
- [ ] Implement continuous interaction until the user exits.
- [ ] Track input and output token consumption.
- [ ] Understand conversation history and context management.

**Concepts:** LLM, API integration, prompts, tokens, request/response handling.

### Phase 2: Building the First AI Agent

**Status: Planned**

- [ ] Understand the difference between an LLM and an AI agent.
- [ ] Create reusable agent instructions.
- [ ] Introduce agent configuration using an `AGENT.md` file.
- [ ] Implement tool calling.
- [ ] Build tools for reading and searching repository files.
- [ ] Implement the agent execution loop.
- [ ] Allow the agent to decide which tools to invoke.

**Concepts:** System prompts, tool calling, function execution, agent loop, decision-making.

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
- [ ] Explore LangGraph and compare framework-based orchestration with the custom implementation.
- [ ] Add automated testing and evaluation.

**Concepts:** Multi-agent systems, orchestration, planning, guardrails, evaluation.

## 📁 Initial Project Structure

```text
ai-repository-assistant/
│
├── agents/
│   └── code_reviewer.md
│
├── tools/
│   ├── file_reader.py
│   ├── code_search.py
│   └── test_finder.py
│
├── agent/
│   ├── executor.py
│   ├── planner.py
│   └── memory.py
│
├── llm/
│   └── client.py
│
├── main.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

The structure will evolve as new capabilities are introduced.

## ⚙️ Getting Started

### Prerequisites

- Python 3.12+
- Access to Claude through an Anthropic API-compatible endpoint.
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
python3 -m pip install anthropic
```

### 4. Configure environment variables

Configure your API credentials and endpoint in your local environment:

```bash
export ANTHROPIC_BASE_URL="your-api-endpoint"
export ANTHROPIC_AUTH_TOKEN="your-api-token"
export ANTHROPIC_MODEL="your-model-name"
```

Use the appropriate API gateway configuration if your provider requires custom headers.

Never commit API tokens or other credentials to GitHub.

### 5. Run the application

```bash
python3 main.py
```

## 📚 Key Learning Areas

This project aims to build practical understanding of:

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

The objective is not just to build an AI-powered application, but to understand the engineering principles behind reliable and maintainable AI agents.

---

**Project Status:** Under Active Development 🚧

**Current Focus:** LLM integration and understanding the fundamentals of AI agent development.