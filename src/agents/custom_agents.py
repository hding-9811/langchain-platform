from langchain.agents import Agent

class CustomAgent(Agent):
    def __init__(self, name, config):
        super().__init__(name, config)
        self.name = name
        self.config = config

    def perform_task(self, user_input):
        # Implement the logic for the agent to perform a task based on user input
        response = f"{self.name} is processing the input: {user_input}"
        return response

    def get_agent_info(self):
        return {
            "name": self.name,
            "config": self.config
        }