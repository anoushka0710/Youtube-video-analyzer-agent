from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.team import Team
from agno.agent import Agent
from dotenv import load_dotenv
from agno.models.groq import Groq
load_dotenv()

db=SqliteDb(db_file="agno.db")

def build_agent():
    return Agent(
        db=db,
        model=Groq(id="openai/gpt-oss-120b"), #MODEL/BRAIN
        markdown=True,
        #tools=[DuckDuckGoTools(),gmail_tools], #WEB SEARCH
        # instructions=[   "You are a personal Gmail assistant.",
        # "Use Gmail tools to retrieve and summarize emails.",
        # "Never send, delete or modify emails.",
        # "Summarize emails concisely."],
        add_datetime_to_context=True,
        add_history_to_context=True,    
         update_memory_on_run=True,

    )
openai_agent = build_agent()
openai_agent.print_response(    "what is the capital of italy?",
    stream=True)
openai_agent.print_response(    "what is the best time to visit there?",
    stream=True)