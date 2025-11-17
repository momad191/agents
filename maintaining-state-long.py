# Maintaining state over longer periods

import os

from dotenv import load_dotenv
# Load environment variables from .env file 
load_dotenv()

openai_api_key=os.getenv('OPENAI_API_KEY')
openai_base_url=os.getenv('OPENAI_BASE_URL')

from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.llms.openai import OpenAI
from llama_index.core.workflow import JsonPickleSerializer, JsonSerializer


def chat(a: str) -> str:
    """A simple chat function that echoes the input message."""
    return 

def remember_names(a: float, b: float) -> float:
    """give the meaning of names"""
    return 


workflow = FunctionAgent(
    name="Agent",
    description="Useful for chating with people",
    llm=OpenAI(model="gpt-4o-mini" , api_key=openai_api_key, api_base=openai_base_url),
    tools=[chat, remember_names],
    system_prompt="You are a helpful assistant",
)


ctx = Context(workflow)

ctx_dict = ctx.to_dict(serializer=JsonSerializer())


restored_ctx = Context.from_dict(
    workflow, ctx_dict, serializer=JsonSerializer()
)



async def main():
    response = await workflow.run(user_msg="Hi, my name is Momadoo!",ctx=ctx)
    print(response)

    response2 = await workflow.run(user_msg="What's my name?",ctx=ctx)
    print(response2)

    # convert our Context to a dictionary object
    ctx_dict = ctx.to_dict(serializer=JsonSerializer())

    # create a new Context from the dictionary
    restored_ctx = Context.from_dict(
        workflow, ctx_dict, serializer=JsonSerializer()
    )

    response3 = await workflow.run(user_msg="What's my name?",ctx=restored_ctx)
    print(response3)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())






