from typing import List
from .contracts import MCPToolContract
from .loader import load_registry

class MCPRegistry:
    def __init__(self):
        self.tools: List[MCPToolContract] = load_registry()

    def list_tools(self):
        return self.tools

    def find_by_source(self, source_type: str):
        return [t for t in self.tools if t.source_type == source_type]

    def find_by_capability(self, capability: str):
        return [t for t in self.tools if capability in t.capabilities]
