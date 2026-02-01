"""Deployment module."""

def deploy_agent(agent, mode: str, **kwargs):
    """Deploy an agent."""
    if mode == "local":
        print(f"Agent '{agent.config.name}' running locally...")
        return {"status": "running", "mode": "local"}
    elif mode == "docker":
        print(f"Agent '{agent.config.name}' deploying to Docker...")
        return {"status": "deploying", "mode": "docker"}
    elif mode == "mcp":
        print(f"Agent '{agent.config.name}' deploying as MCP server...")
        return {"status": "deploying", "mode": "mcp"}
    else:
        raise ValueError(f"Unsupported deployment mode: {mode}")
