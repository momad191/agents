# Using existing tools from LlamaIndex along with custom tools in a FunctionAgent
import os

from dotenv import load_dotenv
# Load environment variables from .env file 
load_dotenv()

openai_api_key=os.getenv('OPENAI_API_KEY')
openai_base_url=os.getenv('OPENAI_BASE_URL')

from llama_index.llms.openai import OpenAI
from llama_index.tools.yahoo_finance import YahooFinanceToolSpec
from llama_index.core.agent.workflow import FunctionAgent
 
finance_tools = YahooFinanceToolSpec().to_tool_list()


def multiply(a: float, b: float) -> float:
    """Multiply two numbers and returns the product"""
    return a * b

def add(a: float, b: float) -> float:
    """Add two numbers and returns the sum"""
    return a + b


# A tool list is just an array, so we can use Python’s extend method to add our own tools to the mix
finance_tools.extend([multiply, add])


workflow = FunctionAgent(
    name="Agent",
    description="Useful for performing financial operations.",
    llm=OpenAI(model="gpt-4o-mini" , api_key=openai_api_key, api_base=openai_base_url),
    tools=finance_tools,
    system_prompt="You are a helpful assistant.",
)
  

async def main():
    response = await workflow.run(
        user_msg="What's the current  price of AUX/USD?"
    )
    print(response)


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

 
