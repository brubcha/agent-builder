# Quick Start Guide - Agent Builder Framework

## Installation (5 minutes)

### Step 1: Navigate to Directory

```bash
# Extract the zip file you downloaded
# Then navigate into it
cd agent-builder
```

### Step 2: Install Python Dependencies

```bash
# Make sure you have Python 3.10+ installed
python --version

# Install the framework in development mode
pip install -e .

# This installs the minimal dependencies
# For full features (optional):
# pip install -e ".[full]"
```

That's it! You're ready to build agents.

---

## Your First Agent (2 minutes)

### Create a file: `my_first_agent.py`

```python
from agent_builder import AgentBuilder

# Create an agent
builder = AgentBuilder(name="my_first_agent")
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

print(f"Success: {result.success}")
print(f"Output: {result.output}")
```

### Run it:

```bash
python my_first_agent.py
```

**You should see:**
```
Success: True
Output: {'greeter': {'status': 'success', 'output': 'Executed greeter: Generate a friendly greeting', ...}}
```

🎉 **Congratulations! You just built and ran your first AI agent!**

---

## Run the Examples (3 minutes)

### Example 1: Hello World

```bash
cd examples/01_hello_world
python hello_world.py
```

This shows the absolute basics.

### Example 2: Marketing Kit Generator

```bash
cd examples/02_marketing_kit
python marketing_kit_generator.py
```

This shows a realistic multi-agent workflow with validation.

---

## Next Steps

### Build Your Own Agent

1. **Start with a spec** (recommended):
   ```bash
   mkdir my_agent
   mkdir my_agent/specs
   ```

2. **Create your vision** (`my_agent/specs/VISION.md`):
   ```markdown
   # Vision
   
   This agent automates [WHAT YOU WANT TO AUTOMATE].
   
   It solves the problem of [PROBLEM].
   ```

3. **Build from spec**:
   ```python
   from agent_builder import AgentBuilder
   
   builder = AgentBuilder.from_specs("./my_agent/specs")
   agent = builder.build()
   ```

### Or Build Directly in Code

```python
from agent_builder import AgentBuilder

builder = AgentBuilder(name="my_custom_agent")

# Add multiple sub-agents
builder.add_subagent(name="step1", task="Do first thing", tools=[])
builder.add_subagent(name="step2", task="Do second thing", context=["step1"], tools=[])
builder.add_subagent(name="step3", task="Do third thing", context=["step2"], tools=[])

# Choose workflow
builder.set_coordinator(workflow="sequential")  # or "parallel", "conditional", "dag"

# Build and run
agent = builder.build()
result = agent.run(inputs={"data": "your input"})
```

---

## Common Patterns

### Pattern 1: Data Pipeline

```python
builder = AgentBuilder(name="data_pipeline")

builder.add_subagent(name="extractor", task="Extract data", tools=["api_client"])
builder.add_subagent(name="transformer", task="Transform data", context=["extractor"], tools=[])
builder.add_subagent(name="loader", task="Load data", context=["transformer"], tools=["database"])

builder.set_coordinator(workflow="sequential")
agent = builder.build()
```

### Pattern 2: Research Assistant

```python
builder = AgentBuilder(name="researcher")

# Parallel research
builder.add_subagent(name="web_search", task="Search web", tools=["web_search"])
builder.add_subagent(name="paper_search", task="Search papers", tools=["arxiv"])
builder.add_subagent(name="news_search", task="Search news", tools=["news_api"])

# Sequential synthesis
builder.add_subagent(
    name="synthesizer", 
    task="Synthesize findings",
    context=["web_search", "paper_search", "news_search"],
    tools=["report_generator"]
)

builder.set_coordinator(workflow="dag")
agent = builder.build()
```

### Pattern 3: Content Generator

```python
builder = AgentBuilder(name="content_generator")

builder.add_subagent(name="researcher", task="Research topic", tools=["web_search"])
builder.add_subagent(name="outliner", task="Create outline", context=["researcher"], tools=[])
builder.add_subagent(name="writer", task="Write content", context=["outliner"], tools=["text_generator"])
builder.add_subagent(name="editor", task="Edit content", context=["writer"], tools=["grammar_checker"])

builder.set_coordinator(workflow="sequential")
agent = builder.build()
```

---

## Add Validation

```python
from pydantic import BaseModel

class MyInput(BaseModel):
    topic: str
    length: int = 1000

class MyOutput(BaseModel):
    content: str
    word_count: int

builder.set_input_schema(MyInput)
builder.set_output_schema(MyOutput)

agent = builder.build()
result = agent.run(inputs={"topic": "AI", "length": 500})
# Automatically validated!
```

---

## Add Security

```python
builder.add_guardrails([
    "no_pii",           # Redact personal information
    "content_filter",   # Filter inappropriate content
    "rate_limit",       # Prevent abuse
])
```

---

## Deploy Your Agent

### Local Development
```python
agent.deploy(mode="local", watch=True)
# Runs locally, hot-reloads on changes
```

### Docker Container
```python
agent.deploy(mode="docker", port=8000)
# Creates Dockerfile and docker-compose.yml
# Starts container on localhost:8000
```

### MCP Server
```python
agent.deploy(mode="mcp", server_name="my_agent")
# Makes agent available to Claude Desktop and other MCP clients
```

---

## Troubleshooting

### "Module not found"
```bash
# Make sure you installed in the agent-builder directory
cd agent-builder
pip install -e .
```

### "Python version too old"
```bash
# Requires Python 3.10+
python --version

# If older, download from python.org
```

### Examples don't work
```bash
# Make sure you're in the example directory
cd examples/01_hello_world
python hello_world.py
```

---

## Get Help

- Check `README.md` for full documentation
- Look at `specs/` for architecture details
- Review `examples/` for patterns
- Create an issue on GitHub

---

## What's Next?

1. ✅ You've installed Agent Builder
2. ✅ You've run your first agent
3. ✅ You've seen the examples

**Now build something awesome!**

Ideas to try:
- Marketing content generator (like Charles's AgentSpace)
- Data pipeline builder (like Rob's API ingestion idea)
- Research assistant
- Code reviewer
- Documentation generator
- Social media manager
- Customer support bot

---

**Happy Building! 🚀**
