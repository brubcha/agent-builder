"""
AgentSpace: Starter Marketing Agent using Agent Builder
"""

from agent_builder import AgentBuilder


def main():
    print("=" * 60)
    print("AgentSpace - Marketing Agent Example")
    print("=" * 60)
    print()

    # 1. Create the main agent
    builder = AgentBuilder(name="AgentSpace")
    builder.set_objective("Generate marketing assets on request, with subagents for each task.")
    builder.set_description("A modular marketing agent that routes requests to specialized subagents.")

    # 2. Add subagents (customize as needed)
    builder.add_subagent(
        name="brand_analyzer",
        task="Analyze brand and extract key info",
        tools=[]  # Register tools as needed
    )
    builder.add_subagent(
        name="copywriter",
        task="Generate marketing copy",
        tools=[]
    )
    builder.add_subagent(
        name="designer",
        task="Create images or banners",
        tools=[]
    )
    builder.add_subagent(
        name="compliance_checker",
        task="Validate assets against brand and legal requirements",
        tools=[]
    )

    # 3. Build the agent
    print("Building AgentSpace...")
    agent = builder.build()
    print("✓ AgentSpace built with subagents: brand_analyzer, copywriter, designer, compliance_checker")
    print()

    # 4. Run the agent with example input
    print("Running AgentSpace with example request...")
    result = agent.run(inputs={
        "request": "Create a product launch email and banner for EcoShoeX",
        "brand": "EcoShoeX",
        "audience": "Eco-conscious millennials",
        "asset_type": ["email", "banner"]
    })

    print()
    print("Results:")
    print("-" * 60)
    print(f"Success: {result.success}")
    print(f"Output: {result.output}")
    print(f"Errors: {result.errors if result.errors else 'None'}")
    print("-" * 60)
    print()
    print("Execution Metadata:")
    print(f"  - Subagents executed: {result.metadata.get('subagents_executed', 'N/A')}")
    print(f"  - Execution time: {result.metadata.get('execution_time', 'N/A')}s")
    print(f"  - Workflow type: {result.metadata.get('workflow_type', 'N/A')}")
    print()
    print("=" * 60)
    print("AgentSpace example completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
