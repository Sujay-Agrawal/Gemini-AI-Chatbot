
import streamlit as st
import os
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

# Initialize Gemini
client = genai.Client(api_key=api_key)

st.title("Gemini Chatbot")
st.caption("Powered by Google Gemini")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Convert Streamlit history into Gemini format
    chat_history = []

    for message in st.session_state.messages:
        chat_history.append({
            "role": "user" if message["role"] == "user" else "model",
            "parts": [{"text": message["content"]}]
        })

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=chat_history
                )

                answer = response.text

                st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Error: {e}")
