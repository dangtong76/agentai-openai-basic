from agents import Agent,Runner
import asyncio
from dotenv import load_dotenv



agent = Agent(
    name="Assistant Agent",
    instructions="You are a helpful assistant that can answer questions and help with tasks.",
)

# # Create Async Agent Part1
# async def main():
#     load_dotenv()
#     result = await Runner.run(agent, "What is the capital of France?")
#     print(result.final_output)

# if __name__ == "__main__":
#     asyncio.run(main())


# Create Async Agent Part2
# 계속 실행하면 응답 순서가 바뀌는것을 확인할수 있음. 이벤트 루프에 병렬로 등록됨
async def query(city: str):
    load_dotenv()
    result = await Runner.run(agent, f"What is the capital of {city}?")
    print(result.final_output)

async def main():
    await asyncio.gather(
        query("France"),
        query("Germany"),
        query("South Korea"),
    )

if __name__ == "__main__":
    asyncio.run(main())