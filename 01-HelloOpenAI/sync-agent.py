from agents import Agent,Runner
from dotenv import load_dotenv

agent = Agent(
    name="Assistant Agent",
    instructions="You are a helpful assistant that can answer questions and help with tasks.",
)

# Create Sync Agent
def main():
    load_dotenv()
    result = Runner.run_sync(agent, "what is capital of Korea?")
    print(result.final_output)

if __name__ == "__main__":
    main()