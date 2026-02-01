"""
Coordinator Module

Handles orchestration and execution of sub-agents in various workflow patterns.
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
import time


class WorkflowType(str, Enum):
    """Supported workflow execution patterns."""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    CONDITIONAL = "conditional"
    DAG = "dag"


class Coordinator:
    """
    Coordinates execution of multiple sub-agents.
    
    Supports various workflow patterns including sequential, parallel,
    conditional, and directed acyclic graph (DAG) execution.
    
    Attributes:
        workflow_type: Type of workflow execution pattern
        subagents: List of sub-agents to coordinate
        max_workers: Maximum parallel workers for parallel execution
    
    Example:
        >>> coordinator = Coordinator(
        ...     workflow_type=WorkflowType.SEQUENTIAL,
        ...     subagents=[agent1, agent2, agent3]
        ... )
        >>> results = coordinator.execute(inputs={}, context={}, tools={})
    """
    
    def __init__(
        self,
        workflow_type: WorkflowType = WorkflowType.SEQUENTIAL,
        subagents: Optional[List[Any]] = None,
        max_workers: int = 4,
        error_handling: str = "stop_on_error",
        max_retries: int = 3,
        **kwargs
    ):
        """
        Initialize a Coordinator.
        
        Args:
            workflow_type: How to execute sub-agents
            subagents: List of SubAgent instances
            max_workers: Max parallel workers (for parallel execution)
            error_handling: How to handle errors (stop_on_error, continue, retry)
            max_retries: Maximum retry attempts for failed sub-agents
            **kwargs: Additional configuration
        """
        self.workflow_type = workflow_type
        self.subagents = subagents or []
        self.max_workers = max_workers
        self.error_handling = error_handling
        self.max_retries = max_retries
        self._execution_log: List[Dict[str, Any]] = []
    
    def execute(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Execute all sub-agents according to workflow type.
        
        Args:
            inputs: Initial input data
            context: Shared context across sub-agents
            tools: Available tools
            
        Returns:
            Dict containing execution results and metadata
        """
        start_time = time.time()
        
        if self.workflow_type == WorkflowType.SEQUENTIAL:
            results = self._execute_sequential(inputs, context, tools)
        elif self.workflow_type == WorkflowType.PARALLEL:
            results = self._execute_parallel(inputs, context, tools)
        elif self.workflow_type == WorkflowType.CONDITIONAL:
            results = self._execute_conditional(inputs, context, tools)
        elif self.workflow_type == WorkflowType.DAG:
            results = self._execute_dag(inputs, context, tools)
        else:
            raise ValueError(f"Unsupported workflow type: {self.workflow_type}")
        
        execution_time = time.time() - start_time
        
        return {
            "status": "success" if results["success"] else "failed",
            "results": results["data"],
            "metadata": {
                "workflow_type": self.workflow_type.value,
                "subagents_executed": len(self.subagents),
                "execution_time": execution_time,
                "context": context
            },
            "errors": results.get("errors", [])
        }
    
    def _execute_sequential(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute sub-agents sequentially, passing context forward."""
        results = {"success": True, "data": {}, "errors": []}
        current_context = context.copy()
        
        for subagent in self.subagents:
            try:
                # Check if subagent has required context
                required_context = {
                    key: current_context.get(key)
                    for key in subagent.context
                    if key in current_context
                }
                
                # Execute subagent
                result = subagent.execute(
                    inputs=inputs,
                    context=required_context,
                    tools=tools
                )
                
                # Add result to context for next subagent
                current_context[subagent.name] = result["output"]
                results["data"][subagent.name] = result
                
                self._log_execution(subagent.name, "success", result)
                
            except Exception as e:
                error_msg = f"SubAgent '{subagent.name}' failed: {str(e)}"
                results["errors"].append(error_msg)
                self._log_execution(subagent.name, "error", {"error": str(e)})
                
                if self.error_handling == "stop_on_error":
                    results["success"] = False
                    break
                elif self.error_handling == "continue":
                    continue
        
        return results
    
    def _execute_parallel(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute sub-agents in parallel."""
        results = {"success": True, "data": {}, "errors": []}
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(
                    subagent.execute,
                    inputs,
                    {k: context.get(k) for k in subagent.context},
                    tools
                ): subagent
                for subagent in self.subagents
            }
            
            for future in as_completed(futures):
                subagent = futures[future]
                try:
                    result = future.result()
                    results["data"][subagent.name] = result
                    self._log_execution(subagent.name, "success", result)
                except Exception as e:
                    error_msg = f"SubAgent '{subagent.name}' failed: {str(e)}"
                    results["errors"].append(error_msg)
                    self._log_execution(subagent.name, "error", {"error": str(e)})
                    
                    if self.error_handling == "stop_on_error":
                        results["success"] = False
        
        return results
    
    def _execute_conditional(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute sub-agents based on conditions."""
        # Placeholder for conditional logic
        # Would evaluate conditions to determine which sub-agents to run
        return self._execute_sequential(inputs, context, tools)
    
    def _execute_dag(
        self,
        inputs: Dict[str, Any],
        context: Dict[str, Any],
        tools: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Execute sub-agents as a directed acyclic graph."""
        # Placeholder for DAG execution
        # Would topologically sort sub-agents based on dependencies
        # and execute in optimal order
        return self._execute_sequential(inputs, context, tools)
    
    def _log_execution(
        self,
        subagent_name: str,
        status: str,
        result: Dict[str, Any]
    ) -> None:
        """Log sub-agent execution."""
        self._execution_log.append({
            "timestamp": time.time(),
            "subagent": subagent_name,
            "status": status,
            "result": result
        })
    
    def get_execution_log(self) -> List[Dict[str, Any]]:
        """Get execution log."""
        return self._execution_log
    
    def add_subagent(self, subagent: Any) -> None:
        """Add a sub-agent to the coordinator."""
        self.subagents.append(subagent)
    
    def remove_subagent(self, name: str) -> bool:
        """Remove a sub-agent by name."""
        for i, subagent in enumerate(self.subagents):
            if subagent.name == name:
                self.subagents.pop(i)
                return True
        return False
    
    def __repr__(self) -> str:
        """String representation."""
        return f"Coordinator(workflow={self.workflow_type.value}, subagents={len(self.subagents)})"
