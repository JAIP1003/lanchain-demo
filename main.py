from constants import openai_key
from langchain.llms import OpenAI
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
openai_key = os.environ["OPENAI_API_KEY"]

st.title("Langchain Demo with OPENAI API")
input_text = st.text_input("Search the Topic u want")

#LLM model

llm = OpenAI(temperature=0.8)

if input_text:
    st.write(llm(input_text))

