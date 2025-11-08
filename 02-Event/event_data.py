from agents import Agent,Runner, ItemHelpers, function_tool
import asyncio
from dotenv import load_dotenv
from pprint import pprint
import json


@function_tool
def get_weather(city: str):
    """ Get the weather in a given city """
    return "30 degrees and {city} is sunny."

agent = Agent(
    name="Assistant Agent",
    instructions="You are a helpful assistant that can answer questions and help with tasks.",
    tools=[get_weather],
)

# Create Streaming Agent
async def main():
    load_dotenv()
    stream = Runner.run_streamed(agent, "what's weather of Seoul?")
    message = ""
    args = ""
    async for event in stream.stream_events():  # async generator 를 반환하기 때문에 async 사용
        if event.type =="raw_response_event":
            event_data_type = event.data.type
            print(f"Event Type: {event.type}")
            if event_data_type == "response.output_text.delta":
                message += event.data.delta
                print(message)
            elif event_data_type == "response.function_call_arguments.delta":
                args += event.data.delta
                print(args)
            elif event_data_type == "response.completed":
                message = ""
                args = ""

if __name__ == "__main__":
    asyncio.run(main())