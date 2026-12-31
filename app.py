
import os
from dotenv import load_dotenv
from langchain_community.llms import Ollama
import streamlit as st

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
env_path = r"D:\GenAiCourse\.env"
load_dotenv(env_path, override=True)

# LangSmith configuration
api_key = os.getenv("LANGSMITH_API_KEY")
if api_key:
    os.environ["LANGSMITH_API_KEY"] = api_key

os.environ["LANGSMITH_PROJECT"] = os.getenv(
    "LANGSMITH_PROJECT", "my-first-project"
)

# Create prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the question asked."),
        ("user", "Question: {question}")
    ]
)

# Streamlit framework
st.title("LangChain Demo with Llama")

input_text = st.text_input("What question do you have?")

# Initialize LLM
llm = Ollama(model="llama3.1")

# Output parser
output_parser = StrOutputParser()

# Create chain
chain = prompt | llm | output_parser

# Generate response
if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)
