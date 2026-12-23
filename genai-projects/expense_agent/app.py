import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
import tools

load_dotenv()
st.title("Expense assistant")
st.caption("Uses made-up sample data for October and November 2026.")
question = st.text_input("Ask about your spending", placeholder="Why did spending rise in November?")

if question:
    calls = []

    def logged(function):
        import functools
        @functools.wraps(function)
        def wrapper(*args, **kwargs):
            result = function(*args, **kwargs)
            calls.append((function.__name__, kwargs or args, result))
            return result
        return wrapper

    config = types.GenerateContentConfig(
        system_instruction="Use the tools for every number. Never estimate or calculate yourself. "
                           "Amounts are in rupees. If data is missing, say so.",
        tools=[logged(f) for f in (tools.list_months, tools.monthly_summary, tools.compare_months)])
    try:
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        reply = client.models.generate_content(
            model=os.getenv("GEMINI_MODEL", "gemini-3.8-flash"), contents=question, config=config)
        st.write(reply.text)
    except Exception as error:
        st.error(f"Could not get an answer. Check your API key and internet. Details: {error}")
    with st.expander("Tool calls, to check the numbers"):
        st.write(calls or "No tool was called, so do not trust any figure above.")
