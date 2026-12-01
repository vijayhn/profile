from model import model
from prompt import prompts
from langchain_core.output_parsers import StrOutputParser
from tools import current_time, generate_password, roll_dice
from langchain.agents import create_agent
from mcp_tools import client
import asyncio

# messages=prompts.invoke({"question": input("Enter your input: ")})
# response = model.invoke(messages)
# tools = [current_time, generate_password, roll_dice]

# model_w_tools = model.bind_tools(tools)

# pipe if you need to use prompts and output parser
# parser = StrOutputParser()
# chain = prompts|model_w_tools|parser
# response = chain.invoke({"question": input("Enter your input: ")})

# agent=create_agent(
#     model=model, 
#     tools=tools
# )   

# response = agent.invoke(
#     { 
#         "messages":[
#             {
#                 "role": "user",
#                 "content": input("enter your input: ")
#             }
#         ]
#     })
# print(response["messages"][-1].content)


async def main():
    tools = await client.get_tools()

    agent = create_agent(
        model=model,
        tools=tools
    )

    result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "Get time and date and generate a password"
                }
            ]
        }
    )

    print("\nFINAL ANSWER")
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
