import os

from dotenv import load_dotenv
# Load environment variables from .env file 
load_dotenv()

# --- Set environment variable correctly ---

openai_api_key=os.getenv('OPENAI_API_KEY')
openai_base_url=os.getenv('OPENAI_BASE_URL')
tavily_api_key=os.getenv('TAVILY_API_KEY')

import asyncio
from llama_index.tools.tavily_research import TavilyToolSpec
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI

# Load API key correctly
tavily_tool = TavilyToolSpec(api_key=tavily_api_key)

# Initialize LLM
llm = OpenAI(model="gpt-4o-mini" , api_key=openai_api_key, api_base=openai_base_url)

# Create the agent
workflow = FunctionAgent(
    tools=tavily_tool.to_tool_list(),
    llm=llm,
    system_prompt="You're a helpful assistant that can search the web for information.",
)

async def main():
    handler = workflow.run(user_msg="What's the weather like in Al Qaseem KSA?", stream_events=True)
    
    async for event in handler.stream_events():
        # event is an AgentStream object but fields you want are in .delta and .content
        if hasattr(event, "delta") and event.delta:
            print(event.delta, end="", flush=True)

if __name__ == "__main__":
    asyncio.run(main())
