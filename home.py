import streamlit as st
import sys
import crewai
import pydantic
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os
from crew import TrialCrew
from gov_crew import GovernmentPerspectiveCrew

folder_path = "gov_output"
st.set_page_config(layout="wide")


def create_topic_list(input_string):
  topics = input_string.split(',')
  topics.sort() 
  topics = [j.strip().title() for j in topics]
  topic_list = []
  for topic in topics:
    # Strip leading/trailing whitespace from each topic
    topic_list.append({'topic': topic.strip().title()})
  return topics, topic_list

def run():
    
    async def main():
        # kickoff_for_each_async is async -> must be awaited
        async_results = await GovernmentPerspectiveCrew().crew().kickoff_for_each_async(
            inputs=input
        )

        # async_results is now a list -> you can iterate
        for i in async_results:
            print(i)

    asyncio.run(main())


st.title("Sentiment Analysis on Public Infrastructure Projects")
st.markdown("Input text or a csv file for the list of projects to start research!")

tabs = st.tabs(["Text", "File"])
with tabs[0]:
    text = st.text_input("Enter List of Projects")
with tabs[1]:
    files = st.file_uploader("Enter List of Projects")

topics, input = create_topic_list(text)


col1, col2, col3 = st.columns([1, 1, 1])
with col2:
    start_research = st.button("🚀 Start Research", use_container_width=False, type="primary")
if start_research:
    run()


expander = st.expander("List of Files")
with expander:
    list = st.container(height=100)
    with list:
        st.write("**Projects Inputted:**")
        st.markdown(topics)
    crew_status = st.columns(4)
    with crew_status[0]:
        tile = st.container(height=350)
        tile.subheader("**Budget Files:**", anchor=False)
        for file_name in os.listdir(folder_path):
            if file_name.endswith(".json") and file_name.startswith("budget_"):
                tile.write(file_name[7:-5])
    with crew_status[1]:
        tile = st.container(height=350)
        tile.subheader("**Compliance Files:**", anchor=False)
        for file_name in os.listdir(folder_path):
            if file_name.endswith(".json") and file_name.startswith("compliance_"):
                tile.write(file_name[11:-5])
    with crew_status[2]:
        tile = st.container(height=350)
        tile.subheader("**Political Files:**", anchor=False)
        for file_name in os.listdir(folder_path):
            if file_name.endswith(".json") and file_name.startswith("political_"):
                tile.write(file_name[10:-5])
    with crew_status[3]:
        tile = st.container(height=350)
        tile.subheader("**Public View Files:**", anchor=False)
        for file_name in os.listdir(folder_path):
            if file_name.endswith(".json") and file_name.startswith("public_"):
                tile.write(file_name[7:-5])