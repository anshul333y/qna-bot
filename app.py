import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

model = init_chat_model("google_genai:gemini-3.5-flash-lite")

st.set_page_config(page_title="AI Q&A Assistant", page_icon="💬", layout="centered")

st.title("💬 AI Q&A Assistant")
st.caption(
    "Ask a question and get an answer powered by Gemini, LangChain and Streamlit."
)

# 1. Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# 2. Display all messages from history on app rerun
for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

# 3. Accept user input
query = st.chat_input("ask your question ?")

if query:
    # Append and display user message
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)

    # Generate AI response
    response = model.invoke(st.session_state.messages)

    # Append and display ai message
    st.chat_message("assistant").markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})
