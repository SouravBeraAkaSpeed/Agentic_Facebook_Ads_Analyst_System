from .base_agent import BaseAgent

class EvaluatorAgent(BaseAgent):
    def __init__(self, config, llm_service):
        super().__init__("Evaluator Agent", config, llm_service)

    def run(self, inputs: dict):
        print(f"[{self.name}] Validating logic...")

        hypothesis = inputs["hypothesis"]
        data = inputs["data"]

        system_prompt = """
        You are the Evaluator Agent.
        Your goal: Verify if the Insight Agent's hypothesis is mathematically supported by the Data.
        
        Rules:
        - If they claim "Fatigue", CTR must be dropping over time.
        - If they claim "CPM Spike", Impressions/Spend ratio must decrease.
        
        Output JSON:
        {
            "is_valid": boolean,
            "confidence_score": float (0.0-1.0),
            "critique": "Explanation of validation"
        }
        """

        import json
        user_prompt = f"Hypothesis: {json.dumps(hypothesis)}\n\nData Evidence:\n{data}"

        return self.llm.get_completion(system_prompt, user_prompt)
