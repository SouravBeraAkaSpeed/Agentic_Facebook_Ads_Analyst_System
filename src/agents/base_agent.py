from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseAgent(ABC):
    def __init__(self, name: str, config: Dict[str, Any], llm_service):
        self.name = name
        self.config = config
        self.llm = llm_service

    @abstractmethod
    def run(self, input_data: Any) -> Any:
        pass
