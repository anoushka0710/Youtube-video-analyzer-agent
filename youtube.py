from textwrap import dedent
from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini
from agno.tools.youtube import YouTubeTools

load_dotenv()

def build_youtube_agent():
    return Agent(
        name="YouTube Agent",
        model=Gemini(id="gemini-2.5-flash"),
        tools=[YouTubeTools()],
        instructions=dedent("""\
            You are an expert YouTube content analyst.
        1. Video Overview: check length and metadata, identify video type.
        2. Timestamps: create precise timestamps for major topic transitions.
           Format: [start_time, end_time, summary]
        3. Organize related segments and track topic progression.
        Do not invent timestamps. Use only the transcript from the tool.
    """),
    add_datetime_to_context=True,
    markdown=True,
)

# youtube_agent = build_youtube_agent()
# youtube_agent.print_response(
#     "Analyze this video: https://www.youtube.com/watch?v=kCc8FmEb1nY",
#     stream=True,
# )