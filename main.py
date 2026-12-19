import os
from dotenv import load_dotenv
from agent import CopilotAgent

load_dotenv()

def main():
    print("Starting AI PC Copilot...")
    # Initialize the agent with API key
    agent = CopilotAgent(api_key=os.getenv("OPENROUTER_API_KEY"))
    agent.run_loop()

if __name__ == "__main__":
    main()
