"""
Main Agent class - the compiled, executable agent.
"""

from typing import Dict, Any, Optional
import json


class Agent:
    """Compiled, executable agent."""
    
    def __init__(self, config, subagents, coordinator, context_manager, tools, input_validator, output_validator):
        self.config = config
        self.subagents = subagents
        self.coordinator = coordinator
        self.context_manager = context_manager
        self.tools = tools
        self.input_validator = input_validator
        self.output_validator = output_validator
    
    def run(self, inputs: Dict[str, Any]) -> 'AgentResult':
        """Execute the agent."""
        # Validate inputs
        if self.input_validator:
            inputs = self.input_validator.validate(inputs)
        
        # Get context
        context = self.context_manager.get_context() if self.context_manager else {}
        
        # Execute via coordinator
        if self.coordinator:
            result = self.coordinator.execute(inputs, context, self.tools)
        else:
            result = {"status": "success", "output": "No subagents defined"}
        
        # Save context
        if self.context_manager:
            self.context_manager.save_context(result)
        
        # Validate output
        if self.output_validator and "output" in result:
            result["output"] = self.output_validator.validate(result["output"])
        
        return AgentResult(
            success=result.get("status") == "success",
            output=result.get("results", result.get("output")),
            metadata=result.get("metadata", {}),
            errors=result.get("errors", [])
        )
    
    def deploy(self, mode: str = "local", **kwargs):
        """Deploy the agent."""
        from ..deployment import deploy_agent
        return deploy_agent(self, mode, **kwargs)


class AgentResult:
    """Result from agent execution."""
    
    def __init__(self, success: bool, output: Any, metadata: Dict, errors: list):
        self.success = success
        self.output = output
        self.metadata = metadata
        self.errors = errors
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "success": self.success,
            "output": self.output,
            "metadata": self.metadata,
            "errors": self.errors
        }
    
    def __repr__(self) -> str:
        return f"AgentResult(success={self.success}, errors={len(self.errors)})"
