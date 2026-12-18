import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_core.tools import tool
from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import MemorySaver

load_dotenv()

search = TavilySearch(
    max_results=5,
    topic="general",
)


@tool
def web_search(query: str) -> str:
    """Search Google for recent results."""
    return search.run(query)


model = init_chat_model("groq:openai/gpt-oss-120b", streaming=True)

st.set_page_config(page_title="AI Q&A Assistant", page_icon="💬", layout="centered")
st.title("💬 AI Q&A Assistant")
st.caption(
    "Ask a question and get an answer powered by Gemini, LangChain and Streamlit."
)

# 1. Initialize session state
if "memory" not in st.session_state:
    st.session_state.memory = MemorySaver()
    st.session_state.messages = []

agent = create_agent(
    model=model,
    tools=[web_search],
    system_prompt="you are a agent and can search on google as well",
    checkpointer=st.session_state.memory,
)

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

    # Generate AI response, Append and display ai message
    response = agent.stream(
        {"messages": [{"role": "user", "content": query}]},
        {"configurable": {"thread_id": "1"}},
        stream_mode="messages",
    )

    aiContainer = st.chat_message("ai")
    with aiContainer:
        space = st.empty()
        message = ""

        for chunk, metadata in response:
            message += chunk.text
            space.write(message)

        st.session_state.messages.append({"role": "ai", "content": message})
