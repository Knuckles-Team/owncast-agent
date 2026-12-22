"""The answer schemas of the configuration reads.

The SDK serves no answer schema for a method that returns a model.
"""

# Row: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024
from __future__ import annotations

from typing import Any

from pydantic import BaseModel
from scion_sdk.mcp.tool_surface import registered_tools

from owncast_agent.api.configuration import AdminServerConfig, WebConfig

__all__ = ["align_served_tools"]

ANSWERS: dict[str, type[BaseModel]] = {
    "owncast_get_server_config": AdminServerConfig,
    "owncast_get_web_config": WebConfig,
}


def align_served_tools(mcp: Any) -> None:
    """Serve the configuration reads with the schema of their model."""
    tools = registered_tools(mcp)
    for name, model in ANSWERS.items():
        tools[name].output_schema = model.model_json_schema()
