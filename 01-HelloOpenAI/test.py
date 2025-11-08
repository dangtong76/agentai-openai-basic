import asyncio
from dotenv import load_dotenv
from openai import AsyncOpenAI

async def main():
    load_dotenv()
    client = AsyncOpenAI()

    response = await client.responses.create(
        model="gpt-4o",  # Or your preferred model
        input="한국의 수도는?"
    )
    print(response.output_text)

if __name__ == "__main__":
    asyncio.run(main())