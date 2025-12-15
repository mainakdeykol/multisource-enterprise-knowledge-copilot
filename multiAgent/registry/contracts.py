from pydantic import BaseModel
from typing import List, Dict, Optional

class MCPToolContract(BaseModel):
    tool_id: str
    name: str
    description: str

    source_type: str            # pdf | github | db | api
    capabilities: List[str]     # search | ingest | query | summarize

    endpoint: str               # MCP server URL
    mcp_version: str = "1.0"

    input_schema: Dict
    output_schema: Dict

    auth_required: bool = False
    permissions: List[str] = []

    avg_latency_ms: Optional[int] = None
    reliability: float = 1.0
