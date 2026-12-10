from langchain.agents import create_agent
from backend.model import llm
from backend.mcp_client import get_mcp_tools
from backend.memory import memory

agent = None


async def get_agent():
    global agent

    if agent is None:
        tools = await get_mcp_tools()

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="""
            You are a helpful AI assistant.

            You can:
            1. Answer general questions.
            2. Get current weather information using weather_tool.
            3. Extract information from websites using website_tool.
            4. Retrieve user records using users_tool.

            Use tools whenever required.
            Give clear and simple answers.
            """,
            checkpointer=memory
        )

    return agent


async def run_agent(user_input, thread_id="default"):

    chatbot = await get_agent()

    response = await chatbot.ainvoke(
        {
            "messages": [
                {"role": "user", "content": user_input}
            ]
        },
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    return response["messages"][-1].content