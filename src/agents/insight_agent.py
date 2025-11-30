from .base_agent import BaseAgent


class InsightAgent(BaseAgent):
    def __init__(self, config, llm_service):
        super().__init__("Insight Agent", config, llm_service)

    def run(self, data_summary: str):
        print(f"[{self.name}] Analyzing patterns...")

        system_prompt = """
        You are an Expert Facebook Ads Analyst.
        
        Task: Analyze the provided dataset summary.
        1. Identify the main trend in ROAS and CTR.
        2. Hypothesize WHY it happened (Fatigue? Seasonality? Cost spike?).
        3. Provide evidence from the table.

        Output JSON:
        {
            "primary_trend": "...",
            "hypothesis": "...",
            "reasoning": "...",
            "confidence_level": "High/Medium/Low"
        }
        """
        return self.llm.get_completion(system_prompt, f"Data Table:\n{data_summary}")
