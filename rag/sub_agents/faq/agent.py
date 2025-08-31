from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from rag.sub_agents.faq import prompt
from rag.tools.rag_query import rag_query

faq_agent = Agent(
    model="gemini-2.0-flash",
    name="faq_agent",
    description="Answer Frequently asked questions about the hotels",
    instruction=prompt.RAG_QUERY_INSTR,
    tools=[rag_query],  # can be sent via email.
)