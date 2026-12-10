from agno.team import Team
from agno.agent import Agent
from dotenv import load_dotenv
from agno.models.groq import Groq
load_dotenv()
eng_agent=Agent(name='EngAgent',role='You answer questions in English')
chi_agent=Agent(name='ChiAgent',role='You answer questions in Chinese')
hindi_agent=Agent(name='HindiAgent',role='You answer questions in Hindi')

team_leader=Team(name='MultiLingualTeam',
          members=[eng_agent,chi_agent,hindi_agent],
          model=Groq(id="openai/gpt-oss-120b"),
          markdown=True,
         

show_members_responses=True,
instructions=["All memebers should answer the question in their respective languages. Do not route just one agent.Output  the responses of all agents."],
          add_datetime_to_context=True,
          debug_mode=True
          )



team_leader.print_response(    "What is capital of France?", markdown=True,
    stream=True)