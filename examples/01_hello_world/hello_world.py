"""
Example 1: Hello World Agent

The simplest possible agent to demonstrate basic functionality.
"""

from agent_builder import AgentBuilder


def main():
    print("=" * 60)
    print("Agent Builder - Hello World Example")
    print("=" * 60)
    print()
    
    # Create a simple agent
    builder = AgentBuilder(name="hello_world_agent")
    builder.set_objective("Greet the user in a friendly way")
    builder.set_description("A simple agent that demonstrates basic functionality")
    
    # Add a single sub-agent
    builder.add_subagent(
        name="greeter",
        task="Generate a friendly greeting message",
        tools=[]
    )
    
    # Build the agent
    print("Building agent...")
    agent = builder.build()
    print(f"✓ Agent '{agent.config.name}' built successfully")
    print()
    
    # Run the agent
    print("Running agent...")
    result = agent.run(inputs={"name": "Developer"})
    
    print()
    print("Results:")
    print("-" * 60)
    print(f"Success: {result.success}")
    print(f"Output: {result.output}")
    print(f"Errors: {result.errors if result.errors else 'None'}")
    print("-" * 60)
    print()
    
    # Show metadata
    print("Execution Metadata:")
    print(f"  - Subagents executed: {result.metadata.get('subagents_executed', 'N/A')}")
    print(f"  - Execution time: {result.metadata.get('execution_time', 'N/A')}s")
    print(f"  - Workflow type: {result.metadata.get('workflow_type', 'N/A')}")
    print()
    
    print("=" * 60)
    print("Example completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
