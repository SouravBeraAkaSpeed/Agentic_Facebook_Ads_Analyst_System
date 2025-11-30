from .base_agent import BaseAgent


class PlannerAgent(BaseAgent):
    def __init__(self, config, llm_service):
        super().__init__("Planner Agent", config, llm_service)

    def run(self, user_query: str):
        print(f"[{self.name}] Planning execution for: '{user_query}'")

        system_prompt = """
        You are the Planner Agent. 
        Analyze the user query and breakdown execution.
        
        Available Tools:
        1. Data Agent: Gets weekly metric summaries.
        2. Insight Agent: Explains trends (Why did ROAS drop?).
        3. Evaluator Agent: Checks if insights are supported by math.
        4. Creative Agent: Writes new ads for bad performers.

        Output JSON format:
        {
            "intent": "string",
            "steps": ["list", "of", "strings"]
        }
        """
        return self.llm.get_completion(system_prompt, user_query)
