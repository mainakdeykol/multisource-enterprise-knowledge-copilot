import json
from pathlib import Path
from .contracts import MCPToolContract

TOOLS_FILE = Path(__file__).parent / "tools.json"

def load_registry():
    with open(TOOLS_FILE) as f:
        data = json.load(f)

    return [MCPToolContract(**tool) for tool in data]
