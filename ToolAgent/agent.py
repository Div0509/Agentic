from google.adk.tools import google_search
from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    tools=[google_search],
    description=f'A helpful assistant that helps with query and search internet when needed',
    instruction='you are a helpful search assistant'
)

