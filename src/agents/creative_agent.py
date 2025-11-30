from .base_agent import BaseAgent


class CreativeAgent(BaseAgent):
    def __init__(self, config, llm_service):
        super().__init__("Creative Agent", config, llm_service)

    def run(self, low_performers: list):
        print(f"[{self.name}] generating copy for {len(low_performers)} ads...")

        system_prompt = """
        You are a Top-tier Copywriter.
        Task: Rewrite underperforming Facebook ads to improve CTR.
        
        Input: List of {campaign, message, current_ctr}.
        
        Strategy:
        - Add urgency.
        - Focus on benefits, not features.
        - Shorten text for mobile.

        Output JSON:
        {
            "recommendations": [
                {
                    "original": "...",
                    "new_headline": "...",
                    "new_body": "...",
                    "reasoning": "..."
                }
            ]
        }
        """
        return self.llm.get_completion(system_prompt, str(low_performers))
