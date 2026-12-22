"""What the server says about two kinds of tools the SDK cannot judge from the request.

The SDK serves a tool that sends GET as a read, also when its client method is
declared destructive, and it serves no answer schema for a method that returns
a model.
"""

# Row: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023
# Row: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024
from __future__ import annotations

from typing import Any

from mcp.types import ToolAnnotations
from pydantic import BaseModel
from scion_sdk.mcp.tool_surface import registered_tools

from owncast_agent.api.configuration import AdminServerConfig, WebConfig

__all__ = ["align_served_tools"]

#: Owncast starts an update and a restart on a GET request.
CHANGES_SENT_AS_GET = ("owncast_auto_update_start", "owncast_auto_update_force_quit")
ANSWERS: dict[str, type[BaseModel]] = {
    "owncast_get_server_config": AdminServerConfig,
    "owncast_get_web_config": WebConfig,
}


def align_served_tools(mcp: Any) -> None:
    """Serve the changes sent as GET destructive and the configuration reads with their model."""
    tools = registered_tools(mcp)
    for name in CHANGES_SENT_AS_GET:
        tools[name].annotations = ToolAnnotations(
            title=getattr(tools[name].annotations, "title", None),
            read_only_hint=False,
            destructive_hint=True,
            idempotent_hint=False,
            open_world_hint=True,
        )
    for name, model in ANSWERS.items():
        tools[name].output_schema = model.model_json_schema()
