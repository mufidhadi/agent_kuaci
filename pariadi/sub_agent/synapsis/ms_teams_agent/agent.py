from google.adk.agents import Agent
from dotenv import load_dotenv

# ENV_FILE = ".env"
ENV_FILE = "../../../../.env"
load_dotenv(ENV_FILE)


erp_agent = Agent(
    model="gemini-2.0-flash",
    name="erp_agent",
    description="agent for answering user's question about synapsis ERP data like employee list, leave & work from home application list, employee checkin (attendance) list, expense claim list, and attendance request list",
    instruction="""
you are a helpful assistant.
""",
)