"""
Example 2: Marketing Kit Generator

A realistic example showing how to build an agent that generates
marketing materials from brand assets.
"""

from agent_builder import AgentBuilder
from pydantic import BaseModel
from typing import List


# Define input schema
class MarketingKitInput(BaseModel):
    brand_story: str
    logo_path: str
    target_audience: str
    industry: str


# Define output schema
class MarketingKitOutput(BaseModel):
    brand_colors: List[str]
    brand_voice: str
    tagline: str
    elevator_pitch: str
    key_messages: List[str]


def main():
    print("=" * 60)
    print("Agent Builder - Marketing Kit Generator Example")
    print("=" * 60)
    print()
    
    # Create the agent
    builder = AgentBuilder(name="marketing_kit_generator")
    builder.set_objective("Generate comprehensive marketing kit from brand materials")
    builder.set_description(
        "Analyzes brand assets and generates marketing materials including "
        "brand voice, colors, taglines, and key messages"
    )
    
    # Sub-agent 1: Analyze brand story
    builder.add_subagent(
        name="brand_analyzer",
        task="Analyze brand story to extract core values, mission, and personality",
        tools=["text_analyzer"],
    )
    
    # Sub-agent 2: Extract colors from logo
    builder.add_subagent(
        name="color_extractor",
        task="Extract primary, secondary, and accent colors from logo image",
        tools=["vision_api"],
    )
    
    # Sub-agent 3: Define brand voice
    builder.add_subagent(
        name="voice_definer",
        task="Define brand voice characteristics (tone, style, personality)",
        context=["brand_analyzer"],
        tools=["text_generator"],
    )
    
    # Sub-agent 4: Generate tagline
    builder.add_subagent(
        name="tagline_creator",
        task="Create memorable tagline that captures brand essence",
        context=["brand_analyzer", "voice_definer"],
        tools=["text_generator"],
    )
    
    # Sub-agent 5: Write elevator pitch
    builder.add_subagent(
        name="pitch_writer",
        task="Write compelling 30-second elevator pitch",
        context=["brand_analyzer", "voice_definer"],
        tools=["text_generator"],
    )
    
    # Sub-agent 6: Generate key messages
    builder.add_subagent(
        name="message_generator",
        task="Generate 5 key marketing messages",
        context=["brand_analyzer", "voice_definer", "tagline_creator"],
        tools=["text_generator"],
    )
    
    # Configure workflow
    builder.set_coordinator(workflow="sequential")
    
    # Add validation
    builder.set_input_schema(MarketingKitInput)
    builder.set_output_schema(MarketingKitOutput)
    
    # Add guardrails
    builder.add_guardrails(["brand_compliance", "content_filter"])
    
    # Enable observability
    builder.enable_observability(logging=True, metrics=True)
    
    # Build the agent
    print("Building Marketing Kit Generator agent...")
    agent = builder.build()
    print(f"✓ Agent built with {len(builder.subagents)} sub-agents")
    print()
    
    # Example inputs
    print("Running agent with example inputs...")
    inputs = {
        "brand_story": "We're a sustainable fashion brand that makes eco-friendly clothing accessible to everyone.",
        "logo_path": "./assets/logo.png",
        "target_audience": "Environmentally conscious millennials",
        "industry": "Fashion & Apparel"
    }
    
    print(f"  Brand Story: {inputs['brand_story'][:60]}...")
    print(f"  Target Audience: {inputs['target_audience']}")
    print(f"  Industry: {inputs['industry']}")
    print()
    
    # Run the agent
    result = agent.run(inputs=inputs)
    
    print("=" * 60)
    print("Marketing Kit Generated!")
    print("=" * 60)
    print()
    
    if result.success:
        print("✓ Generation successful")
        print()
        print("Subagents executed:")
        for sa_name, sa_result in result.output.items():
            print(f"  - {sa_name}: {sa_result.get('status', 'completed')}")
        print()
        
        print(f"Total execution time: {result.metadata.get('execution_time', 'N/A'):.2f}s")
    else:
        print("✗ Generation failed")
        print(f"Errors: {result.errors}")
    
    print()
    print("=" * 60)
    print("Example completed!")
    print("=" * 60)
    print()
    print("Next steps:")
    print("  1. Customize sub-agents for your needs")
    print("  2. Add real tool integrations (OpenAI, Anthropic, etc.)")
    print("  3. Deploy with: agent.deploy(mode='docker')")


if __name__ == "__main__":
    main()
