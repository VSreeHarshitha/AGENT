from langchain_core.messages import SystemMessage, HumanMessage


# System Message
def get_system_message():

    return SystemMessage(
        content="You are a helpful AI assistant. Explain concepts in simple words."
    )


# Human Message
def get_human_message(question):

    return HumanMessage(content=question)