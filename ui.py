import streamlit as st
from dotenv import load_dotenv
from agno.agent import Agent
from youtube import build_youtube_agent
st.set_page_config(
    page_title="YouTube video analyzer",
    layout="centered"
)
st.write("# YouTube Video Analyzer")
@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent=get_agent()

video=st.text_input("Enter YouTube video URL:")
button=st.button("Analyze Video")
if video and button:
    with st.spinner("Analyzing video..."):
        response= agent.run(
            f"Analyze this video: {video}",
        )
    st.markdown("### Analysis Result:")
    st.markdown(response.content)
        
