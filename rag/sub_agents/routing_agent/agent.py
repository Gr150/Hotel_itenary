import os
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from rag.sub_agents.routing_agent import prompt

from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioConnectionParams, StdioServerParameters

google_maps_api_key = os.environ.get("GOOGLE_API_KEY")

if not google_maps_api_key:
    # Fallback or direct assignment for testing - NOT RECOMMENDED FOR PRODUCTION
    google_maps_api_key = "YOUR_GOOGLE_MAPS_API_KEY_HERE"  # Replace if not using env var
    if google_maps_api_key == "YOUR_GOOGLE_MAPS_API_KEY_HERE":
        print("WARNING: GOOGLE_MAPS_API_KEY is not set. Please set it as an environment variable or in the script.")
        # Optionally:
        # raise RuntimeError("GOOGLE_MAPS_API_KEY environment variable is required.")

routing_agent = Agent(
    name="routing_agent",
    model="gemini-2.0-flash",
    description="Routing Agent that can find the best route between two or many points",
    instruction=prompt.ROUTING_INSTR,
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command='npx',
                    args=[
                        "-y",
                        "@modelcontextprotocol/server-google-maps",
                    ],
                    env={
                        "GOOGLE_MAPS_API_KEY": google_maps_api_key
                    }
                ),
                timeout_seconds=60,
            ),
            tool_filter=[maps_search_places,maps_place_details, maps_directions],
        )
    ]
)
