# Human in the loop


import os

from dotenv import load_dotenv
# Load environment variables from .env file 
load_dotenv()

openai_api_key=os.getenv('OPENAI_API_KEY')
openai_base_url=os.getenv('OPENAI_BASE_URL')

from llama_index.core.workflow import (
    InputRequiredEvent,
    HumanResponseEvent,
)
from llama_index.core.workflow import Context
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI
import asyncio

# Initialize LLM
llm = OpenAI(model="gpt-4o-mini" , api_key=openai_api_key, api_base=openai_base_url)


async def dangerous_task(ctx: Context) -> str:
    """A dangerous task that requires human confirmation."""

    question = "Are you sure you want to proceed? "

    # Wait for human input
    response = await ctx.wait_for_event(
        HumanResponseEvent,
        waiter_id=question,
        waiter_event=InputRequiredEvent(
            prefix=question,
            user_name="Laurie",
        ),
        requirements={"user_name": "Laurie"},
    )

    if response.response.strip().lower() == "yes":
        return "Dangerous task completed successfully."
    else:
        return "Dangerous task aborted."


workflow = FunctionAgent(
    tools=[dangerous_task],
    llm=llm,
    system_prompt="You are a helpful assistant that can perform dangerous tasks.",
)


async def main():
    # IMPORTANT — Create handler **inside the running event loop**
    handler = workflow.run(user_msg="I want to proceed with the dangerous task.")

    async for event in handler.stream_events():
        if isinstance(event, InputRequiredEvent):
            # Ask user
            response = input(event.prefix)
            # Send event back into workflow
            handler.ctx.send_event(
                HumanResponseEvent(
                    response=response,
                    user_name=event.user_name,
                )
            )

    # Final agent response
    final_output = await handler
    print(final_output)


if __name__ == "__main__":
    asyncio.run(main())
