# Installation Guide

## Windows Installation

### Prerequisites

1. **Python 3.10 or higher** (You have Python 3.14.2 ✓)
2. **Git** (You have git 2.34.1 ✓)
3. **Docker** (You have Docker 29.1.3 ✓)

### Step-by-Step Installation

#### Option 1: Quick Install (Recommended)

Open PowerShell or Command Prompt:

```powershell
# Navigate to the extracted folder
cd C:\path\to\agent-builder

# Install the package
pip install -e .
```

Done! Skip to "Verify Installation" below.

#### Option 2: Install with Virtual Environment (Best Practice)

```powershell
# Navigate to the extracted folder
cd C:\path\to\agent-builder

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install the package
pip install -e .
```

#### Option 3: Install with Full Features

```powershell
cd C:\path\to\agent-builder
pip install -e ".[full]"
```

This installs additional packages like langchain, openai, docker SDK, etc.

### Verify Installation

```powershell
# Test import
python -c "from agent_builder import AgentBuilder; print('✓ Agent Builder installed successfully!')"

# Run hello world example
cd examples\01_hello_world
python hello_world.py
```

If you see output without errors, you're ready to go!

---

## Troubleshooting

### Issue: "No module named 'agent_builder'"

**Solution:**
```powershell
# Make sure you're in the agent-builder directory
cd agent-builder
pip install -e .
```

### Issue: "pip not found"

**Solution:**
```powershell
# Python 3.14 should have pip, but if not:
python -m ensurepip --upgrade
```

### Issue: Permission denied

**Solution:**
Run PowerShell as Administrator, or use:
```powershell
pip install --user -e .
```

### Issue: Virtual environment activation fails

**Solution:**
```powershell
# Enable script execution (run PowerShell as Admin)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again
.\venv\Scripts\activate
```

---

## What Gets Installed

### Core Package Structure:
```
agent-builder/
├── src/agent_builder/       # Main package
│   ├── core/                # Core classes
│   ├── deployment/          # Deployment tools
│   └── ...
├── examples/                # Example agents
├── specs/                   # Specification docs
├── tests/                   # Unit tests
└── docs/                    # Documentation
```

### Python Packages Installed:
- `pydantic` - Data validation
- `pyyaml` - YAML parsing
- `anthropic` - Claude API (optional)

### With `[full]`:
- `langchain` - LLM orchestration
- `langgraph` - Graph workflows
- `openai` - GPT API
- `docker` - Container management

---

## Next Steps

1. ✓ Installation complete
2. 📖 Read `QUICK_START.md` for your first agent
3. 🎯 Check out `examples/` for patterns
4. 📚 Review `specs/` for architecture

---

## Uninstall

If you need to uninstall:

```powershell
pip uninstall agent-builder
```

---

## Getting Help

- Check `README.md` for full documentation
- Review `QUICK_START.md` for tutorials
- Look at examples in `examples/` directory
- Create an issue on GitHub
