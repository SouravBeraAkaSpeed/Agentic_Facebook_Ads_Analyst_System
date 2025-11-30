# Kasparro Agentic Facebook Analyst

![Python](https://img.shields.io/badge/Python-3.10%2B-blue) ![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-orange)

An autonomous multi-agent system designed to analyze Facebook Ads performance. It uses Google's **Gemini 1.5 Flash** to diagnose ROAS fluctuations, validate hypotheses with data, and automatically generate improved ad creative copy for underperforming campaigns.

## 🤖 Architecture

The system follows a sequential agentic workflow:

1.  **Planner Agent:** Decomposes the user's high-level query (e.g., "Why did performance drop?") into an execution plan.
2.  **Data Agent:** Loads raw CSV data, aggregates weekly metrics using Pandas, and identifies low-CTR campaigns.
3.  **Insight Agent:** Analyzes the aggregated data to identify trends (e.g., Creative Fatigue, Seasonality) and formulates a hypothesis.
4.  **Evaluator Agent:** acting as a critic, it statistically validates the hypothesis against the raw data to ensure the AI isn't hallucinating.
5.  **Creative Agent:** Generates new, optimized ad copy (Headlines/Body) for ads identified as having low CTR.

## 📂 Project Structure

```text
kasparro-agentic-fb-analyst/
├── config/
│   └── config.yaml       # Thresholds, Model settings, File paths
├── data/
│   └── README.md         # Data documentation
├── logs/                 # System logs
├── reports/              # Generated outputs (Markdown reports, JSON insights)
├── src/
│   ├── agents/           # Individual agent logic
│   ├── utils/            # LLM wrapper (Gemini) and helpers
│   └── __init__.py
├── .env                  # API Keys (Not committed)
├── generate_data.py      # Script to create synthetic Facebook Ads data
├── run.py                # Main orchestration script
├── requirements.txt      # Python dependencies
└── README.md
```

## 🚀 Getting Started

### 1. Prerequisites
*   Python 3.10 or higher.
*   A Google Cloud Project with the **Gemini API** enabled.
*   An API Key from [Google AI Studio](https://aistudio.google.com/).

### 2. Installation

Clone the repository and install dependencies:

```bash
# Clone the repo
git clone https://github.com/yourusername/kasparro-agentic-fb-analyst.git
cd kasparro-agentic-fb-analyst

# Create virtual environment (Recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the root directory:

```bash
touch .env
```

Add your Google API Key:

```text
GOOGLE_API_KEY=your_actual_api_key_here
```

### 4. Data Generation

Since this is a demo environment, you need to generate synthetic Facebook Ads data first:

```bash
python generate_data.py
```
*This creates `data/synthetic_fb_ads_data.csv` with 60 days of realistic ad performance data, including a simulated performance drop in the last 2 weeks.*

## 🏃 Usage

Run the main analysis script by passing a query in quotes:

```bash
python run.py "Analyze why ROAS dropped last week"
```

### Execution Flow
You will see the agents working in the console:
1.  **Planner** maps out the steps.
2.  **Data Agent** loads the CSV and prints a summary.
3.  **Insight Agent** looks at the table and blames "Creative Fatigue" (usually).
4.  **Evaluator Agent** checks if CTR actually dropped (Validation).
5.  **Creative Agent** rewrites the bad ads.

## 📊 Outputs

After the script finishes, check the `reports/` folder:

1.  **`reports/report.md`**: A clean, formatted report for marketers containing the diagnosis, validation score, and new ad copy.
2.  **`reports/insights.json`**: The structured data used by the system (useful for debugging or frontend integration).
3.  **`reports/creatives.json`**: Specific JSON file containing the old vs. new ad variations.

## ⚙️ Customization (`config.yaml`)

You can tweak the system behavior in `config/config.yaml`:

```yaml
thresholds:
  low_ctr: 0.012         # Ads with CTR < 1.2% get rewritten
  confidence_min: 0.7    # Insights below this confidence are flagged

llm:
  model: "gemini-2.5-flash" 
  temperature: 0.2       # Lower = more analytical/deterministic
```

## 🛠 Troubleshooting

*   **`ValueError: Data failed to load`**: Make sure you ran `python generate_data.py` before running the main script.
*   **`Quota exceeded`**: The system uses the free tier of Gemini Flash. If you hit rate limits, the `llm.py` wrapper will automatically fall back to a "Mock Mode" to let the script finish running for demonstration purposes.
*   **JSON Errors**: The system includes a robust parser that handles single quotes and Markdown formatting often returned by LLMs.

## 📝 License

MIT License.
