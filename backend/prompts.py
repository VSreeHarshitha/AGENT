from langchain_core.prompts import (
    PromptTemplate,
    ChatPromptTemplate
)


# 1. Basic Prompt Template
prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in simple words with an example."
)


# 2. Chat Prompt Template
chat_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI assistant. Explain concepts in simple words."
    ),
    (
        "human",
        "{question}"
    )
])