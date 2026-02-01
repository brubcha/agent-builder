"""
Agent Builder Core Module

This module provides the main AgentBuilder class for creating, configuring,
and deploying AI agents.
"""

from typing import Any, Dict, List, Optional, Union, Callable
from pathlib import Path
import yaml
import json
from pydantic import BaseModel, Field

from .subagent import SubAgent
from .coordinator import Coordinator, WorkflowType
from .context import ContextManager
from .validators import InputValidator, OutputValidator


class AgentConfig(BaseModel):
    """Configuration model for an agent."""
    name: str
    objective: str = ""
    description: str = ""
    version: str = "0.1.0"
    llm_provider: str = "anthropic"
    llm_model: str = "claude-sonnet-4.5"
    context_strategy: str = "memory"
    workflow_type: str = "sequential"
    guardrails: List[str] = Field(default_factory=list)
    observability: Dict[str, bool] = Field(default_factory=lambda: {
        "logging": True,
        "metrics": False,
        "tracing": False
    })


class AgentBuilder:
    """
    Main class for building AI agents.
    
    Supports both code-first and spec-driven agent creation,
    with built-in orchestration, validation, and deployment.
    
    Example:
        >>> builder = AgentBuilder(name="my_agent")
        >>> builder.set_objective("Generate marketing content")
        >>> builder.add_subagent(name="writer", task="Write copy", tools=["text_generator"])
        >>> agent = builder.build()
        >>> result = agent.run(inputs={"topic": "AI"})
    """
    
    def __init__(self, name: str, **kwargs):
        """
        Initialize a new AgentBuilder.
        
        Args:
            name: Unique name for the agent
            **kwargs: Additional configuration options
        """
        self.config = AgentConfig(name=name, **kwargs)
        self.subagents: List[SubAgent] = []
        self.tools: Dict[str, Callable] = {}
        self.coordinator: Optional[Coordinator] = None
        self.context_manager: Optional[ContextManager] = None
        self.input_validator: Optional[InputValidator] = None
        self.output_validator: Optional[OutputValidator] = None
        self._specs_dir: Optional[Path] = None
        
    @classmethod
    def from_specs(cls, specs_dir: Union[str, Path], **kwargs) -> "AgentBuilder":
        """
        Create an AgentBuilder from specification documents.
        
        Args:
            specs_dir: Path to directory containing spec files
            **kwargs: Override configuration options
            
        Returns:
            Configured AgentBuilder instance
            
        Example:
            >>> builder = AgentBuilder.from_specs("./my_agent/specs")
            >>> agent = builder.build()
        """
        specs_dir = Path(specs_dir)
        if not specs_dir.exists():
            raise ValueError(f"Specs directory not found: {specs_dir}")
        
        # Read configuration from specs
        config_file = specs_dir / "config.yaml"
        if config_file.exists():
            with open(config_file) as f:
                config_data = yaml.safe_load(f)
        else:
            # Extract config from markdown files
            config_data = cls._extract_config_from_specs(specs_dir)
        
        # Merge with kwargs
        config_data.update(kwargs)
        
        builder = cls(**config_data)
        builder._specs_dir = specs_dir
        
        # Load subagents from specs
        subagents_file = specs_dir / "subagents.yaml"
        if subagents_file.exists():
            with open(subagents_file) as f:
                subagents_data = yaml.safe_load(f)
                for sa_data in subagents_data.get("subagents", []):
                    builder.add_subagent(**sa_data)
        
        return builder
    
    @staticmethod
    def _extract_config_from_specs(specs_dir: Path) -> Dict[str, Any]:
        """Extract configuration from markdown spec files."""
        config = {}
        
        # Read VISION.md for name and objective
        vision_file = specs_dir / "00-VISION.md"
        if vision_file.exists():
            content = vision_file.read_text()
            # Simple extraction - could be more sophisticated
            if "Product Vision" in content:
                lines = content.split("\n")
                for line in lines:
                    if line.startswith("**") and "is" in line:
                        # Extract objective from vision statement
                        config["objective"] = line.split("**")[1]
                        break
        
        return config
    
    def set_objective(self, objective: str) -> "AgentBuilder":
        """
        Set the agent's primary objective.
        
        Args:
            objective: What the agent should accomplish
            
        Returns:
            Self for method chaining
        """
        self.config.objective = objective
        return self
    
    def set_description(self, description: str) -> "AgentBuilder":
        """
        Set the agent's description.
        
        Args:
            description: Detailed description of agent capabilities
            
        Returns:
            Self for method chaining
        """
        self.config.description = description
        return self
    
    def add_subagent(
        self,
        name: str,
        task: str,
        tools: Optional[List[str]] = None,
        context: Optional[List[str]] = None,
        llm_model: Optional[str] = None,
        output_schema: Optional[BaseModel] = None,
        **kwargs
    ) -> "AgentBuilder":
        """
        Add a specialized sub-agent to the agent.
        
        Args:
            name: Unique name for the sub-agent
            task: Specific task this sub-agent performs
            tools: List of tool names this sub-agent can use
            context: List of keys from previous sub-agents this one needs
            llm_model: Specific LLM model for this sub-agent (optional)
            output_schema: Pydantic model for validating output
            **kwargs: Additional sub-agent configuration
            
        Returns:
            Self for method chaining
            
        Example:
            >>> builder.add_subagent(
            ...     name="extractor",
            ...     task="Extract key information from text",
            ...     tools=["text_parser"],
            ...     output_schema=ExtractedData
            ... )
        """
        subagent = SubAgent(
            name=name,
            task=task,
            tools=tools or [],
            context=context or [],
            llm_model=llm_model or self.config.llm_model,
            output_schema=output_schema,
            **kwargs
        )
        self.subagents.append(subagent)
        return self
    
    def register_tool(self, tool: Callable, name: Optional[str] = None) -> "AgentBuilder":
        """
        Register a custom tool for use by sub-agents.
        
        Args:
            tool: Callable function to register as a tool
            name: Tool name (defaults to function name)
            
        Returns:
            Self for method chaining
            
        Example:
            >>> @builder.register_tool
            ... def my_custom_tool(text: str) -> str:
            ...     return text.upper()
        """
        tool_name = name or tool.__name__
        self.tools[tool_name] = tool
        return self
    
    def set_coordinator(
        self,
        workflow: Union[str, WorkflowType] = WorkflowType.SEQUENTIAL,
        **kwargs
    ) -> "AgentBuilder":
        """
        Configure how sub-agents are coordinated.
        
        Args:
            workflow: Execution pattern (sequential, parallel, conditional, dag)
            **kwargs: Additional coordinator configuration
            
        Returns:
            Self for method chaining
            
        Example:
            >>> builder.set_coordinator(workflow="parallel", max_workers=4)
        """
        if isinstance(workflow, str):
            workflow = WorkflowType(workflow)
        
        self.coordinator = Coordinator(
            workflow_type=workflow,
            subagents=self.subagents,
            **kwargs
        )
        return self
    
    def set_llm(
        self,
        provider: str,
        model: str,
        fallback: Optional[str] = None,
        **kwargs
    ) -> "AgentBuilder":
        """
        Configure the LLM provider and model.
        
        Args:
            provider: LLM provider (anthropic, openai, google, local)
            model: Model identifier
            fallback: Fallback model if primary fails
            **kwargs: Additional LLM configuration
            
        Returns:
            Self for method chaining
        """
        self.config.llm_provider = provider
        self.config.llm_model = model
        if fallback:
            self.config.llm_fallback = fallback
        return self
    
    def add_guardrails(self, guardrails: List[str]) -> "AgentBuilder":
        """
        Add security and safety guardrails.
        
        Args:
            guardrails: List of guardrail identifiers
                       (e.g., "no_pii", "content_filter", "rate_limit")
            
        Returns:
            Self for method chaining
        """
        self.config.guardrails.extend(guardrails)
        return self
    
    def enable_observability(
        self,
        logging: bool = True,
        metrics: bool = False,
        tracing: bool = False,
        dashboard_port: Optional[int] = None
    ) -> "AgentBuilder":
        """
        Enable observability features.
        
        Args:
            logging: Enable structured logging
            metrics: Enable metrics collection
            tracing: Enable distributed tracing
            dashboard_port: Port for local metrics dashboard
            
        Returns:
            Self for method chaining
        """
        self.config.observability = {
            "logging": logging,
            "metrics": metrics,
            "tracing": tracing,
            "dashboard_port": dashboard_port
        }
        return self
    
    def set_context_strategy(
        self,
        mode: str = "memory",
        persistence: Optional[str] = None,
        **kwargs
    ) -> "AgentBuilder":
        """
        Configure context management strategy.
        
        Args:
            mode: Context mode (memory, file, knowledge_graph, vector_db)
            persistence: Persistence backend (sqlite, postgres, redis)
            **kwargs: Additional context configuration
            
        Returns:
            Self for method chaining
        """
        self.config.context_strategy = mode
        self.context_manager = ContextManager(
            mode=mode,
            persistence=persistence,
            **kwargs
        )
        return self
    
    def set_input_schema(self, schema: BaseModel) -> "AgentBuilder":
        """
        Set input validation schema.
        
        Args:
            schema: Pydantic model for input validation
            
        Returns:
            Self for method chaining
        """
        self.input_validator = InputValidator(schema)
        return self
    
    def set_output_schema(self, schema: BaseModel) -> "AgentBuilder":
        """
        Set output validation schema.
        
        Args:
            schema: Pydantic model for output validation
            
        Returns:
            Self for method chaining
        """
        self.output_validator = OutputValidator(schema)
        return self
    
    def build(self) -> "Agent":
        """
        Build the agent from configuration.
        
        Returns:
            Executable Agent instance
            
        Raises:
            ValueError: If configuration is invalid
        """
        # Validate configuration
        self._validate_config()
        
        # Create coordinator if not set
        if self.coordinator is None and self.subagents:
            self.set_coordinator()
        
        # Create context manager if not set
        if self.context_manager is None:
            self.set_context_strategy()
        
        # Build the agent
        from .agent import Agent
        
        agent = Agent(
            config=self.config,
            subagents=self.subagents,
            coordinator=self.coordinator,
            context_manager=self.context_manager,
            tools=self.tools,
            input_validator=self.input_validator,
            output_validator=self.output_validator
        )
        
        return agent
    
    def _validate_config(self):
        """Validate agent configuration."""
        if not self.config.name:
            raise ValueError("Agent name is required")
        
        if self.subagents and not self.coordinator:
            # Will auto-create sequential coordinator
            pass
        
        # Validate subagent tools are registered
        for subagent in self.subagents:
            for tool in subagent.tools:
                if tool not in self.tools and tool not in self._get_builtin_tools():
                    print(f"Warning: Tool '{tool}' not registered for subagent '{subagent.name}'")
    
    @staticmethod
    def _get_builtin_tools() -> List[str]:
        """Get list of built-in tool names."""
        return [
            "file_read",
            "file_write",
            "web_search",
            "api_call",
            "text_parser"
        ]
    
    def save_config(self, output_path: Union[str, Path]) -> None:
        """
        Save agent configuration to file.
        
        Args:
            output_path: Path to save configuration (YAML or JSON)
        """
        output_path = Path(output_path)
        config_dict = self.config.model_dump()
        
        # Add subagents
        config_dict["subagents"] = [
            sa.model_dump() for sa in self.subagents
        ]
        
        if output_path.suffix == ".json":
            with open(output_path, "w") as f:
                json.dump(config_dict, f, indent=2)
        else:
            with open(output_path, "w") as f:
                yaml.dump(config_dict, f, default_flow_style=False)
    
    @classmethod
    def load_config(cls, config_path: Union[str, Path]) -> "AgentBuilder":
        """
        Load agent configuration from file.
        
        Args:
            config_path: Path to configuration file
            
        Returns:
            Configured AgentBuilder instance
        """
        config_path = Path(config_path)
        
        if config_path.suffix == ".json":
            with open(config_path) as f:
                config_data = json.load(f)
        else:
            with open(config_path) as f:
                config_data = yaml.safe_load(f)
        
        # Extract subagents
        subagents_data = config_data.pop("subagents", [])
        
        builder = cls(**config_data)
        
        for sa_data in subagents_data:
            builder.add_subagent(**sa_data)
        
        return builder


# Convenience decorator for tool registration
def tool(func: Callable) -> Callable:
    """
    Decorator to mark a function as an agent tool.
    
    Example:
        >>> @tool
        ... def my_tool(x: str) -> str:
        ...     return x.upper()
    """
    func._is_agent_tool = True
    return func
