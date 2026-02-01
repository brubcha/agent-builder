# How To Use Guide: Building Your Own Agentic Project with Agent Builder

## Overview
This guide explains how to use Agent Builder as a dependency in your own projects, so you can build custom agents (like AgentSpace) without copying or modifying the framework code.

---

## 1. Install Agent Builder

- If you have the Agent Builder source code locally:
  ```sh
  pip install -e /path/to/agent-builder
  ```
- If Agent Builder is published to PyPI:
  ```sh
  pip install agent-builder
  ```

---

## 2. Set Up Your New Project

- Create a new folder for your project (e.g., `AgentSpace/`).
- (Optional) Create and activate a virtual environment:
  ```sh
  python -m venv venv
  # Windows:
  .\venv\Scripts\activate
  # Mac/Linux:
  source venv/bin/activate
  ```
- (Optional) Add a `requirements.txt` listing `agent-builder` as a dependency.

---

## 3. Create Your Agent Script

- In your new project, create a Python file (e.g., `agentspace.py`).
- Import Agent Builder:
  ```python
  from agent_builder import AgentBuilder, SubAgent
  ```
- Use the Agent Builder API to define your agent, subagents, and logic.

---

## 4. Example Starter Script

```python
from agent_builder import AgentBuilder

def main():
    builder = AgentBuilder(name="AgentSpace")
    builder.set_objective("Generate marketing assets on request.")
    builder.add_subagent(name="copywriter", task="Write marketing copy", tools=[])
    builder.add_subagent(name="designer", task="Create images", tools=[])
    agent = builder.build()
    result = agent.run(inputs={"request": "Create a launch email and banner for EcoShoeX"})
    print(result.output)

if __name__ == "__main__":
    main()
```

---

## 5. Run and Iterate

- Run your script:
  ```sh
  python agentspace.py
  ```
- Edit, extend, and test as needed.

---

## 6. Best Practices
- Keep Agent Builder as a dependency, not as copied code.
- Use virtual environments for isolation.
- Add your own README and documentation.
- Use the examples in Agent Builder as templates for advanced workflows.

---

## 7. Need Help?
- See Agent Builder's README.md and QUICK_START.md for more patterns.
- Ask for help or open issues on the Agent Builder repository.
