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
            continue
        elif event.type == "agent_updated_stream_event":
            print(f"Event Type: Agent updated to {event.new_agent.name}")
        elif event.type == "run_item_stream_event":
            print(f"Event Item type: {event.item.type}")
            if event.item.type == "tool_call_item":
                print(f"    Event Item: {event.item.raw_item.to_dict()}")
            elif event.item.type == "tool_call_output_item":
                print(f"    Event Item: {event.item.output}")
            elif event.item.type =="message_output_item":
                print(f"    Event Item: {ItemHelpers.text_message_output(event.item)}")

if __name__ == "__main__":
    asyncio.run(main())