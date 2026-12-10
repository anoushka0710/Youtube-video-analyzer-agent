from agno.agent import Agent
from agno.models.groq import Groq
from agno.models.openai.responses import OpenAIResponses
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.google.gmail import GmailTools
load_dotenv()

from agno.tools.yfinance import YFinanceTools

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"), #MODEL/BRAIN
        markdown=True,
        
        tools=[DuckDuckGoTools(),YFinanceTools(all=True)], #WEB SEARCH
        description="You are an investment analyst that researches stock prices, analyst recommendations, and stock fundamentals.",

    instructions=["Use given tools whenever required.Format your response using markdown and use tables to display data where possible."],

        add_datetime_to_context=True,
        debug_mode=True

    )
openai_agent = build_agent()
openai_agent.print_response(    "Share the MSFT stock price and analyst recommendations", markdown=True)