"""Input and output validation."""

from typing import Any, Dict
from pydantic import BaseModel, ValidationError


class InputValidator:
    """Validates agent inputs."""
    
    def __init__(self, schema: BaseModel):
        self.schema = schema
    
    def validate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Validate input data."""
        try:
            validated = self.schema(**data)
            return validated.model_dump()
        except ValidationError as e:
            raise ValueError(f"Input validation failed: {e}")


class OutputValidator:
    """Validates agent outputs."""
    
    def __init__(self, schema: BaseModel):
        self.schema = schema
    
    def validate(self, data: Any) -> Any:
        """Validate output data."""
        try:
            validated = self.schema(**data) if isinstance(data, dict) else data
            return validated.model_dump() if hasattr(validated, 'model_dump') else validated
        except ValidationError as e:
            raise ValueError(f"Output validation failed: {e}")
