"""Context management for agents."""

from typing import Dict, Any, Optional


class ContextManager:
    """Manages context across agent executions."""
    
    def __init__(self, mode: str = "memory", persistence: Optional[str] = None, **kwargs):
        self.mode = mode
        self.persistence = persistence
        self._context: Dict[str, Any] = {}
    
    def get_context(self) -> Dict[str, Any]:
        """Retrieve current context."""
        return self._context.copy()
    
    def save_context(self, data: Dict[str, Any]) -> None:
        """Save execution context."""
        self._context.update(data)
    
    def clear_context(self) -> None:
        """Clear stored context."""
        self._context.clear()
