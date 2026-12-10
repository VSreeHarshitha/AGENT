import streamlit as st
import requests
import uuid
import os


# Page Configuration
st.set_page_config(
    page_title="My AI Agent",
    page_icon="🤖"
)

st.title("🤖 My AI Agent")

# Select Chat Mode
mode = st.selectbox(
    "Choose Chat Mode",
    ["Normal Chat (LCEL Chain)", "AI Agent (MCP Tools)"]
)


# Initialize Conversation ID
if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = str(uuid.uuid4())


# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []


# Clear history when switching modes
if "previous_mode" not in st.session_state:
    st.session_state.previous_mode = mode

if st.session_state.previous_mode != mode:
    st.session_state.messages = []
    st.session_state.conversation_id = str(uuid.uuid4())
    st.session_state.previous_mode = mode


# Display Previous Messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat Input
user_input = st.chat_input("Ask me anything...")


if user_input:

    # Display User Message
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Select API Endpoint
    BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

    if mode == "Normal Chat (LCEL Chain)":
        endpoint = f"{BACKEND_URL}/chain-chat"
    else:
        endpoint = f"{BACKEND_URL}/chat"

    # Get AI Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = requests.post(
                    endpoint,
                    json={
                        "message": user_input,
                        "conversation_id": st.session_state.conversation_id
                    },
                    timeout=120
                )

                response.raise_for_status()

                answer = response.json()["response"]

                st.write(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except requests.exceptions.RequestException as e:

                st.error(f"Backend Error: {e}")