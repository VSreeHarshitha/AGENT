from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from backend.messages import get_system_message

from backend.model import llm

from backend.prompts import (
    prompt,
    chat_prompt
)

from backend.output_parsers import (
    string_parser,
    json_parser,
    list_parser
)


# 1. Basic PromptTemplate Chain
basic_chain = prompt | llm | string_parser


# 2. ChatPromptTemplate Chain
chat_chain = chat_prompt | llm | string_parser


# 3. JSON Output Chain
json_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful assistant. Return the answer in JSON format only."
    ),
    (
        "human",
        "Provide information about {topic}.\n{format_instructions}"
    )
])

json_chain = (
    {
        "topic": lambda x: x["topic"],
        "format_instructions": lambda x: json_parser.get_format_instructions()
    }
    | json_prompt
    | llm
    | json_parser
)


# 4. List Output Chain
list_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful assistant. Return only a comma-separated list."
    ),
    (
        "human",
        "Give me {count} technologies used in {topic}."
    )
])

list_chain = list_prompt | llm | list_parser

# 5. Message Based Chain

message_prompt = ChatPromptTemplate.from_messages([
    get_system_message(),
    ("human", "{question}")
])

message_chain = message_prompt | llm | string_parser