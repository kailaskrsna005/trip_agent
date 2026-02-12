from langchain_groq import ChatGroq
import os

# Paste your Groq API key here
os.environ["GROQ_API_KEY"] = "groq-api-key"

def run_agent(user_prompt):

    llm = ChatGroq(
        model="llama-3.1-8b-instant",   # stable and powerful
        temperature=0.7
    )

    response = llm.invoke(user_prompt)

    return response.content