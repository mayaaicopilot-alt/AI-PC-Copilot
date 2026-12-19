import time
from perception import PerceptionEngine
from action import ActionEngine

class CopilotAgent:
    def __init__(self, api_key):
        self.api_key = api_key
        self.perception = PerceptionEngine()
        self.action = ActionEngine()
        
    def run_loop(self):
        print("Agent running loop...")
        while True:
            # Simple loop
            time.sleep(5)
