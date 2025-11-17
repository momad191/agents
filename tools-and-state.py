import os

from dotenv import load_dotenv
# Load environment variables from .env file 
load_dotenv()

openai_api_key=os.getenv('OPENAI_API_KEY')
openai_base_url=os.getenv('OPENAI_BASE_URL')

from llama_index.llms.openai import OpenAI
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.core.workflow import Context
from llama_index.core.agent.workflow import AgentWorkflow

 
# Initialize the LLM
llm = OpenAI(model="gpt-4o-mini" , api_key=openai_api_key, api_base=openai_base_url)



# the tool to get the name from the agent state
async def set_name(ctx: Context, name: str) -> str:
    async with ctx.store.edit_state() as ctx_state:
        ctx_state["state"]["name"] = name
    return f"Name set to {name}"


workflow = AgentWorkflow.from_tools_or_functions(
    [set_name],
    llm=llm,
    system_prompt="You are a helpful assistant that can set a name.",
    initial_state={"name": "unset"},
)



ctx = Context(workflow)


async def main():
    # check if it knows a name before setting it
    response = await workflow.run(user_msg="What's my name?", ctx=ctx)
    print(str(response))


    response2 = await workflow.run(user_msg="My name is Laurie", ctx=ctx)
    print(str(response2))


    state = await ctx.store.get("state")
    print("Name as stored in state: ", state["name"])



if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
