from agents import Agent, Runner, function_tool
from dotenv import load_dotenv
import asyncio


@function_tool
def get_weather(city: str):
    """ Get the weather in a given city """
    return "The weather in {city} is sunny."


geography_agent = Agent(
    name="Geography Expert Agent",
    instructions="너는 지리 전문가야. 지리돠 관련된 질문에 대해 사용자가 알기 쉽게 답젼을 제공해야해.",
    handoff_description="지리 질문과 관련한 답변을 제공하는 에이전트.",
)

echonomics_agent = Agent(
    name="Echonomics Expert Agent",
    instructions="너는 경제 전문가야. 경제와 관련된 질문에 대해 사용자가 알기 쉽게 답젼을 제공해야해.",
    handoff_description="경제 질문과 관련한 답변을 제공하는 에이전트.",
)

main_agent = Agent(
    name="Main Agent",
    instructions="너는 사용자의 질문을 맨 앞에서 처리하는 에이전트야. 만약 니가 처리 할 수 있는 일이 아니라면, 다른 에이전트에게 넘겨줘.",
    tools=[get_weather],
    handoffs=[geography_agent, echonomics_agent],
)

async def main():
    load_dotenv()
    result = await Runner.run(main_agent,"한국 수출에서 가장 큰 산업은 어떤 산업이야?")
    print(result.last_agent.name)
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
