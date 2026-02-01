# Agent Builder Framework

**A spec-driven, production-ready framework for building AI agents that don't degrade over time.**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🚀 Quick Start

### Installation

```bash
# Navigate to the agent-builder directory
cd agent-builder

# Install in development mode
pip install -e .

# Or install with all features
pip install -e ".[full]"
```

### Your First Agent in 30 Seconds

```python
from agent_builder import AgentBuilder

# Create an agent
builder = AgentBuilder(name="hello_agent")
builder.set_objective("Say hello to the world")

# Add a sub-agent
builder.add_subagent(
    name="greeter",
    task="Generate a friendly greeting",
    tools=[]
)

# Build and run
agent = builder.build()
result = agent.run(inputs={"name": "World"})

print(result.output)
# Output: Executed greeter: Generate a friendly greeting
```

---

## 🎯 Why Agent Builder?

Current AI development suffers from:
- ❌ **Context degradation** - agents forget what they learned
- ❌ **"Vibe coding"** - fast but poor quality code
- ❌ **No composability** - can't reuse agents as building blocks
- ❌ **Deployment complexity** - weeks to go from prototype to production

Agent Builder solves these problems:
- ✅ **Spec-driven development** - maintain context over time
- ✅ **Production-ready** - one-command deployment
- ✅ **Composable** - agents as building blocks (MCP compatible)
- ✅ **Secure** - built-in validation and guardrails

---

## 📦 Core Features

### 1. Spec-Driven Development

Build agents from specifications, not just code:

```python
# Start with specs
builder = AgentBuilder.from_specs("./my_agent/specs")
agent = builder.build()
```

Your specs directory:
```
my_agent/specs/
├── 00-VISION.md        # What are we building?
├── 01-PROBLEM.md       # What problem does it solve?
├── 02-OBJECTIVES.md    # What are the goals?
└── 03-REQUIREMENTS.md  # What must it do?
```

### 2. Sub-Agent Orchestration

Break complex tasks into specialized sub-agents:

```python
builder = AgentBuilder(name="content_generator")

# Each sub-agent does ONE thing well
builder.add_subagent(
    name="researcher",
    task="Research the topic",
    tools=["web_search"]
)

builder.add_subagent(
    name="writer",
    task="Write article based on research",
    context=["researcher"],  # Uses researcher's output
    tools=["text_generator"]
)

builder.add_subagent(
    name="editor",
    task="Edit and polish the article",
    context=["writer"],
    tools=["grammar_checker"]
)

# Orchestrate the workflow
builder.set_coordinator(workflow="sequential")
```

### 3. Multiple Workflows

Choose how your sub-agents execute:

```python
# Sequential (one after another)
builder.set_coordinator(workflow="sequential")

# Parallel (all at once)
builder.set_coordinator(workflow="parallel", max_workers=4)

# Conditional (if/else logic)
builder.set_coordinator(workflow="conditional")

# DAG (complex dependencies)
builder.set_coordinator(workflow="dag")
```

### 4. Built-in Validation

Type-safe inputs and outputs:

```python
from pydantic import BaseModel

class ArticleInput(BaseModel):
    topic: str
    word_count: int = 1000

class ArticleOutput(BaseModel):
    title: str
    content: str
    tags: list[str]

builder.set_input_schema(ArticleInput)
builder.set_output_schema(ArticleOutput)

agent = builder.build()
result = agent.run(inputs={"topic": "AI", "word_count": 500})
# Automatically validated!
```

### 5. Context Management

Agents remember what they've learned:

```python
builder.set_context_strategy(
    mode="knowledge_graph",
    persistence="sqlite"
)

agent = builder.build()

# First run
result1 = agent.run(inputs={"task": "analyze data"})

# Second run - has context from first run
result2 = agent.run(inputs={"task": "continue analysis"})
```

### 6. Security Guardrails

Built-in safety features:

```python
builder.add_guardrails([
    "no_pii",           # Detect and redact PII
    "content_filter",   # Filter harmful content
    "rate_limit",       # Prevent abuse
])

agent = builder.build()
result = agent.run(inputs={"text": "My SSN is 123-45-6789"})
# PII automatically redacted!
```

### 7. One-Command Deployment

Deploy anywhere with one command:

```python
agent = builder.build()

# Deploy locally
agent.deploy(mode="local", watch=True)

# Deploy to Docker
agent.deploy(mode="docker", port=8000)

# Deploy as MCP server (for Claude Desktop, etc.)
agent.deploy(mode="mcp", server_name="my_agent")
```

---

## 📚 Examples

### Example 1: Marketing Kit Generator

```python
from agent_builder import AgentBuilder

builder = AgentBuilder(name="marketing_kit_generator")

builder.add_subagent(
    name="brand_analyzer",
    task="Analyze brand story and extract key themes",
    tools=["text_analyzer"]
)

builder.add_subagent(
    name="color_extractor",
    task="Extract brand colors from logo",
    tools=["vision_api"]
)

builder.add_subagent(
    name="copy_writer",
    task="Write marketing copy using brand voice",
    context=["brand_analyzer", "color_extractor"],
    tools=["text_generator"]
)

builder.set_coordinator(workflow="sequential")
agent = builder.build()

result = agent.run(inputs={
    "brand_story": "./story.pdf",
    "logo": "./logo.png"
})
```

### Example 2: Data Pipeline Builder

```python
builder = AgentBuilder(name="api_ingestion_pipeline")

builder.add_subagent(
    name="api_analyzer",
    task="Analyze API documentation",
    tools=["doc_reader"]
)

builder.add_subagent(
    name="code_generator",
    task="Generate ingestion code",
    context=["api_analyzer"],
    tools=["code_generator"]
)

builder.add_subagent(
    name="validator",
    task="Test with sample data",
    context=["code_generator"],
    tools=["data_validator"]
)

agent = builder.build()
agent.deploy(mode="docker")
```

### Example 3: Research Assistant

```python
builder = AgentBuilder(name="research_assistant")

# Parallel research from multiple sources
builder.add_subagent(
    name="academic_researcher",
    task="Search academic papers",
    tools=["arxiv_search"]
)

builder.add_subagent(
    name="news_researcher",
    task="Search recent news",
    tools=["web_search"]
)

builder.add_subagent(
    name="social_researcher",
    task="Analyze social media discussions",
    tools=["twitter_api"]
)

# Sequential synthesis
builder.add_subagent(
    name="synthesizer",
    task="Synthesize all research into report",
    context=["academic_researcher", "news_researcher", "social_researcher"],
    tools=["report_generator"]
)

builder.set_coordinator(workflow="dag")
agent = builder.build()
```

---

## 🔧 Configuration

### Via Code

```python
builder = AgentBuilder(
    name="my_agent",
    llm_provider="anthropic",
    llm_model="claude-sonnet-4.5",
    context_strategy="knowledge_graph",
    observability={"logging": True, "metrics": True}
)
```

### Via YAML

```yaml
# config.yaml
name: my_agent
llm_provider: anthropic
llm_model: claude-sonnet-4.5
context_strategy: knowledge_graph
observability:
  logging: true
  metrics: true
  tracing: false

subagents:
  - name: researcher
    task: Research the topic
    tools:
      - web_search
  - name: writer
    task: Write content
    context:
      - researcher
```

```python
builder = AgentBuilder.load_config("config.yaml")
agent = builder.build()
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         AgentBuilder (Builder)          │
│  - Defines agent structure              │
│  - Configures sub-agents                │
│  - Sets workflow patterns               │
└─────────────┬───────────────────────────┘
              │ builds
              ▼
┌─────────────────────────────────────────┐
│            Agent (Executor)             │
│  ┌─────────────────────────────────┐   │
│  │  Coordinator                     │   │
│  │  - Orchestrates sub-agents       │   │
│  │  - Manages workflow execution    │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │  SubAgent 1   SubAgent 2   ...  │   │
│  │  - Specialized tasks             │   │
│  │  - Uses tools                    │   │
│  └─────────────────────────────────┘   │
│  ┌─────────────────────────────────┐   │
│  │  Context Manager                 │   │
│  │  - Stores execution context      │   │
│  │  - Prevents degradation          │   │
│  └─────────────────────────────────┘   │
└─────────────────────────────────────────┘
```

---

## 🚀 Deployment Options

### Local Development

```bash
python my_agent.py
```

### Docker Container

```python
agent.deploy(mode="docker", port=8000)
```

Generates:
- `Dockerfile`
- `docker-compose.yml`
- Starts container on `localhost:8000`

### MCP Server

```python
agent.deploy(mode="mcp", server_name="my_agent")
```

Makes your agent available to:
- Claude Desktop
- Other MCP clients
- Composable with other agents

---

## 📖 Documentation

- **Quick Start:** This README
- **Full Specs:** See `specs/` directory
- **Examples:** See `examples/` directory
- **API Reference:** Coming soon

---

## 🤝 Contributing

We welcome contributions! Please see:
- Spec documents in `specs/` for architecture decisions
- Follow the spec-driven development process
- Ensure tests pass (`pytest`)
- Follow code style (`black`, `ruff`)

---

## 📄 License

MIT License - see LICENSE file for details

---

## 🙏 Acknowledgments

Built on insights from:
- Rob's spec-driven development philosophy
- Docker's cagent pattern
- LangChain/LangGraph orchestration
- MCP protocol for composability

---

## 🔮 Roadmap

- [x] v0.1.0 - Core framework (you are here!)
- [ ] v0.2.0 - Web UI for visual agent design
- [ ] v0.3.0 - Agent marketplace
- [ ] v0.4.0 - Enterprise features (SSO, RBAC)
- [ ] v0.5.0 - Cloud deployment (AWS, GCP, Azure)

---

## 💬 Community

- **Issues:** Report bugs or request features on GitHub
- **Discussions:** Join the conversation
- **Discord:** Coming soon

---

**Built with ❤️ for developers who care about quality AI systems**
