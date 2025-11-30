import sys
import yaml
import json
import os
from src.utils.llm import LLMService
from src.agents.data_agent import DataAgent
from src.agents.planner_agent import PlannerAgent
from src.agents.insight_agent import InsightAgent
from src.agents.evaluator_agent import EvaluatorAgent
from src.agents.creative_agent import CreativeAgent


def main():
    if len(sys.argv) < 2:
        print("Usage: python run.py 'Analyze ROAS drop'")
        return

    # Load Config
    with open("config/config.yaml") as f:
        config = yaml.safe_load(f)

    # Initialize Gemini Wrapper
    llm = LLMService(config)

    # Instantiate Agents
    planner = PlannerAgent(config, llm)
    data_agent = DataAgent(config, llm)
    insight_agent = InsightAgent(config, llm)
    evaluator = EvaluatorAgent(config, llm)
    creative_agent = CreativeAgent(config, llm)

    # 1. Plan
    query = sys.argv[1]
    plan = planner.run(query)

    # 2. Data
    print("\n--- 🔍 Gathering Data ---")
    data_out = data_agent.run(query)

    # 3. Analyze
    print("\n--- 🧠 Generating Insights ---")
    analysis = insight_agent.run(data_out["summary_table"])

    # 4. Evaluate
    print("\n--- ⚖️ Validating Hypotheses ---")
    validation = evaluator.run(
        {"hypothesis": analysis, "data": data_out["summary_table"]}
    )

    # 5. Creative Action
    print("\n--- 🎨 Optimizing Creatives ---")
    creatives = {}
    if validation.get("is_valid", False):
        creatives = creative_agent.run(data_out["low_performers"])
    else:
        print("Skipping creative generation (Hypothesis rejected by Evaluator).")

    # Save Outputs
    os.makedirs("reports", exist_ok=True)

    final_report = {
        "plan": plan,
        "insights": analysis,
        "validation": validation,
        "creative_suggestions": creatives,
    }

    with open("reports/insights.json", "w") as f:
        json.dump(final_report, f, indent=2)

    # Generate Markdown Report
    md_report = f"""
# Facebook Performance Analysis

## 1. Diagnosis
**Trend:** {analysis.get('primary_trend')}  
**Hypothesis:** {analysis.get('hypothesis')}  
**Confidence:** {analysis.get('confidence_level')}

## 2. Validation
{validation.get('critique')} (Score: {validation.get('confidence_score')})

## 3. Recommended Actions
"""
    if creatives.get("recommendations"):
        for rec in creatives["recommendations"]:
            md_report += f"- **Replace:** '{rec['original']}'\n  **With:** '{rec['new_headline']}'\n  **Why:** {rec['reasoning']}\n\n"

    with open("reports/report.md", "w") as f:
        f.write(md_report)

    print("\n✅ Done. Check reports/report.md")


if __name__ == "__main__":
    main()
