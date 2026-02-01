"""
SubAgent Module

Defines specialized sub-agents that perform specific tasks within a larger agent.
"""

from typing import List, Optional, Any, Dict
from pydantic import BaseModel, Field


class SubAgentConfig(BaseModel):
    """Configuration for a sub-agent."""
    name: str
    task: str
    tools: List[str] = Field(default_factory=list)
    context: List[str] = Field(default_factory=list)
    llm_model: str = "claude-sonnet-4.5"
    max_retries: int = 3
    timeout: int = 300
    output_schema: Optional[Dict[str, Any]] = None


class SubAgent:
    """
    A specialized agent that performs a specific task.
    
    SubAgents are building blocks that can be orchestrated together
    to create complex agent workflows.
    
    Attributes:
        name: Unique identifier for this sub-agent
        task: Description of what this sub-agent does
        tools: List of tool names this sub-agent can use
        context: List of context keys needed from previous sub-agents
        llm_model: LLM model to use for this sub-agent
    
    Example:
        >>> subagent = SubAgent(
        ...     name="data_extractor",
        ...     task="Extract structured data from text",
        ...     tools=["text_parser", "json_formatter"],
        ...     context=["raw_text"]
        ... )
    """
    
    def __init__(
        self,
        name: str,
        task: str,
        tools: Optional[List[str]] = None,
        context: Optional[List[str]] = None,
        llm_model: str = "claude-sonnet-4.5",
        output_schema: Optional[BaseModel] = None,
        **kwargs
    ):
        """
        Initialize a SubAgent.
        
        Args:
            name: Unique name for this sub-agent
            task: Description of the task this sub-agent performs
            tools: List of tool names available to this sub-agent
            context: List of context keys from previous sub-agents
            llm_model: LLM model identifier
            output_schema: Pydantic model for output validation
            **kwargs: Additional configuration options
        """
        self.config = SubAgentConfig(
            name=name,
            task=task,
            tools=tools or [],
            context=context or [],
            llm_model=llm_model,
            **kwargs
        )
        self.output_schema = output_schema
        self._execution_history: List[Dict[str, Any]] = []
    
    @property
    def name(self) -> str:
        """Get sub-agent name."""
        return self.config.name
    
    @property
    def task(self) -> str:
        """Get sub-agent task description."""
        return self.config.task
    
    @property
    def tools(self) -> List[str]:
        """Get list of available tools."""
        return self.config.tools
    
    @property
    def context(self) -> List[str]:
        """Get list of required context keys."""
        return self.config.context
    
    def execute(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Execute the sub-agent's task.
        
        Args:
            inputs: Input data for this execution
            context: Context from previous sub-agents
            tools: Available tools for this sub-agent
            
        Returns:
            Dict containing execution results
        """
        # This is a placeholder - actual implementation would use LLM
        result = {
            "status": "success",
            "output": f"Executed {self.name}: {self.task}",
            "metadata": {
                "subagent": self.name,
                "tools_used": [],
                "context_used": list(context.keys())
            }
        }
        
        # Store execution history
        self._execution_history.append({
            "inputs": inputs,
            "context": context,
            "result": result
        })
        
        return result
    
    def validate_output(self, output: Any) -> bool:
        """
        Validate output against schema if defined.
        
        Args:
            output: Output to validate
            
        Returns:
            True if valid, False otherwise
        """
        if self.output_schema is None:
            return True
        
        try:
            self.output_schema(**output)
            return True
        except Exception:
            return False
    
    def get_execution_history(self) -> List[Dict[str, Any]]:
        """Get execution history for this sub-agent."""
        return self._execution_history
    
    def model_dump(self) -> Dict[str, Any]:
        """Serialize sub-agent configuration."""
        return self.config.model_dump()
    
    def __repr__(self) -> str:
        """String representation of sub-agent."""
        return f"SubAgent(name='{self.name}', task='{self.task}', tools={self.tools})"
