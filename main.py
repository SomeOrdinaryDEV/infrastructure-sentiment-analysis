import streamlit as st
import sys
import crewai
import pydantic
import asyncio
from dotenv import load_dotenv
load_dotenv()
import os
from gov_crew import GovernmentPerspectiveCrew
from crew import TrialCrew


output=GovernmentPerspectiveCrew().crew().kickoff(inputs={"topic": "Ejipura Flyover"})
print(output)

"""
def create_topic_list(input_string):
  topics = input_string.split(',')
  topics.sort() 
  topics = [j.strip().title() for j in topics]
  topic_list = []
  for topic in topics:
    # Strip leading/trailing whitespace from each topic
    topic_list.append({'topic': topic.strip().title()})
  return topics, topic_list

text = input("Enter List of Suppliers")

topics, input = create_topic_list(text)

print(topics, input)

def run():
    
    async def main():
        # kickoff_for_each_async is async -> must be awaited
        async_results = await TrialCrew().crew().kickoff_for_each_async(
            inputs=input
        )

        # async_results is now a list -> you can iterate
        for i in async_results:
            print(i)

    asyncio.run(main())

run()
"""