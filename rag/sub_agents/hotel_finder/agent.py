from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from rag.sub_agents.faq import prompt
from rag.tools.price_check import query_hotels

faq_agent = Agent(
    model="gemini-2.0-flash",
    name="hotel_finder_agent",
    description="Answer Frequently asked questions about the hotels and their prices",
    instruction=prompt.HOTEL_FINDER_INSTR,
    tools=[query_hotels],  # can be sent via email.
)