from agents import Agent, Runner, function_tool, SQLiteSession
from dotenv import load_dotenv
import asyncio

session = SQLiteSession("dangtong", "memory-history.db")

@function_tool
def get_weather(city: str):
    """ Get the weather in a given city """
    return "30 degrees and {city} is sunny."


agent = Agent(
    name="Assistant Agent",
    instructions="너는 유능한 비서야. 사용자의 질문에 대해 적절한 답변을 제공해야해.",
    tools=[get_weather],
)

async def main():
    load_dotenv()
    result = await Runner.run(
        agent,
        "안녕!? 내이름은 당통이야. 너는 누구야?",
        session=session,
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
