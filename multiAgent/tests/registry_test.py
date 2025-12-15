### Smoke Test

from multiAgent.registry.manager import MCPRegistry

registry = MCPRegistry()

print(registry.find_by_source("pdf"))
print(registry.find_by_capability("summarize"))
