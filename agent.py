from agno.agent import Agent

from agno.models.groq import Groq
from agno.models.openai.responses import OpenAIResponses
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.google.gmail import GmailTools
load_dotenv()

# Connect to Gmail with read-only access

gmail_tools = GmailTools(
    credentials_path="credentials.json",
    token_path="token.json",
    scopes=["https://www.googleapis.com/auth/gmail.readonly"],

    # Expose only three tools
    include_tools=[
        "get_latest_emails",
        "get_unread_emails",
        "search_emails",
        "get_message",
    ],

    max_results=5,
    max_body_length=3000,
)


def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"), #MODEL/BRAIN
        markdown=True,
        tools=[DuckDuckGoTools(),gmail_tools], #WEB SEARCH
        instructions=[   "You are a personal Gmail assistant.",
        "Use Gmail tools to retrieve and summarize emails.",
        "Never send, delete or modify emails.",
        "Summarize emails concisely."],
        add_datetime_to_context=True,

    )
openai_agent = build_agent()
openai_agent.print_response(    "Show me my latest 5 unread emails.",
    stream=True)