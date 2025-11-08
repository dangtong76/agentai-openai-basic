from agents import Agent,Runner, ItemHelpers
import asyncio
from dotenv import load_dotenv

agent = Agent(
    name="Assistant Agent",
    instructions="You are a helpful assistant that can answer questions and help with tasks.",
)

#Create Streaming Agent
async def main():
    load_dotenv()
    stream = Runner.run_streamed_async(agent, "what is capital of Korea?")
    async for event in stream.stream_events():  # async generator 를 반환하기 때문에 async 사용
        if event.type == "run_item_stream_event":
            if event.item.type == "message_output_item":
                print(ItemHelpers.text_message_output(event.item))

if __name__ == "__main__":
    asyncio.run(main())
