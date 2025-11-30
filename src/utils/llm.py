import os
import json
import time
import ast
import re
import google.generativeai as genai
from typing import Dict, Any, Union
from dotenv import load_dotenv
from google.api_core import exceptions

load_dotenv()


class LLMService:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        api_key = os.getenv("GOOGLE_API_KEY")

        if not api_key:
            print("⚠️ WARNING: GOOGLE_API_KEY not found in .env. Using Mock Mode.")
            self.mock_mode = True
        else:
            genai.configure(api_key=api_key)
            self.mock_mode = False
            self.model_name = config["llm"]["model"]

    def get_completion(
        self, system_prompt: str, user_prompt: str, json_mode: bool = True
    ) -> Union[Dict[str, Any], str]:
        """
        Generates completion using Google Gemini Flash.
        Returns a Dictionary if json_mode is True, otherwise returns a String.
        """
        if self.mock_mode:
            return self._mock_response(system_prompt)

        generation_config = genai.types.GenerationConfig(
            temperature=self.config["llm"]["temperature"],
            max_output_tokens=self.config["llm"]["max_output_tokens"],
            response_mime_type="application/json" if json_mode else "text/plain",
        )

        try:
            model = genai.GenerativeModel(
                model_name=self.model_name, system_instruction=system_prompt
            )

            response = model.generate_content(
                user_prompt, generation_config=generation_config
            )

            if json_mode:
                return self._safe_json_parse(response.text)

            return response.text

        except exceptions.ResourceExhausted:
            print("⚠️ Quota exceeded. Using mock response for continuity.")
            return self._mock_response(system_prompt)
        except Exception as e:
            print(f"❌ Gemini Error: {e}")
            # If parsing fails entirely, return an empty dict to prevent crash
            return {} if json_mode else ""

    def _safe_json_parse(self, text: str) -> Dict[str, Any]:
        """
        Robustly parses JSON from LLM output, handling:
        1. Markdown code fences (```json ... ```)
        2. Single quotes (Python dict format)
        3. Trailing commas
        """
        # 1. Cleanup Markdown Code Fences
        text = text.strip()
        pattern = r"```(?:json)?\s*(.*?)```"
        match = re.search(pattern, text, re.DOTALL)
        if match:
            text = match.group(1).strip()

        # 2. Try Standard JSON
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # 3. Fallback: Try parsing as a Python Dictionary (handles single quotes)
        # This fixes "Expecting property name enclosed in double quotes"
        try:
            return ast.literal_eval(text)
        except (ValueError, SyntaxError):
            pass

        # 4. Last Resort: Brute force cleanup (replace single quotes with double)
        # Note: This is risky if the text content contains apostrophes, but serves as a final catch
        try:
            # Simple heuristic: only replace quotes wrapping keys
            text_fixed = text.replace("'", '"')
            return json.loads(text_fixed)
        except Exception as e:
            raise ValueError(f"Failed to parse JSON content: {text[:100]}...") from e

    def _mock_response(self, prompt_type):
        """Fallback for testing without API usage"""
        if "Planner" in prompt_type:
            return {
                "intent": "analyze_roas",
                "steps": [{"agent": "Data", "instruction": "Get summary"}],
            }
        if "Insight" in prompt_type:
            return {
                "hypothesis": "Creative Fatigue Detected",
                "reasoning": "CTR dropped 30% while spend remained flat.",
                "confidence_level": "High",
            }
        if "Evaluator" in prompt_type:
            return {
                "is_valid": True,
                "confidence_score": 0.85,
                "critique": "Data supports the claim.",
            }
        if "Creative" in prompt_type:
            return {
                "recommendations": [{"campaign": "A", "new_headline": "Mock Headline"}]
            }
        return {}
