import pandas as pd
from typing import Optional, List, Dict, Any
from .base_agent import BaseAgent


class DataAgent(BaseAgent):
    def __init__(self, config: Dict[str, Any], llm_service):
        super().__init__("Data Agent", config, llm_service)
        # Type hint self.df so the linter knows it can be a DataFrame
        self.df: Optional[pd.DataFrame] = None

    def load_data(self) -> None:
        path = self.config["data"]["path"]
        try:
            self.df = pd.read_csv(path)
            # Ensure date column is datetime objects
            self.df["date"] = pd.to_datetime(self.df["date"])
        except FileNotFoundError:
            raise Exception(
                f"Data file not found at {path}. Run generate_data.py first."
            )

    def _ensure_data(self) -> pd.DataFrame:
        """Helper to ensure data is loaded and satisfies type checker."""
        if self.df is None:
            self.load_data()

        # Explicit check for Pylance/MyPy
        if self.df is None:
            raise ValueError("Data failed to load.")

        return self.df

    def get_summary(self) -> str:
        # Use the helper to get a guaranteed DataFrame
        df = self._ensure_data()

        # Weekly aggregation
        df_weekly = (
            df.set_index("date")
            .resample("W")
            .agg(
                {
                    "spend": "sum",
                    "revenue": "sum",
                    "impressions": "sum",
                    "clicks": "sum",
                }
            )
        )

        # Calculate calculated metrics
        # specific numpy handling for div by zero safety could be added here
        df_weekly["roas"] = df_weekly["revenue"] / df_weekly["spend"]
        df_weekly["ctr"] = df_weekly["clicks"] / df_weekly["impressions"]

        # Return last 5 weeks as markdown table
        return df_weekly.tail(5).to_markdown()

    def get_low_ctr_ads(self) -> List[Dict[str, Any]]:
        # Use the helper to get a guaranteed DataFrame
        df = self._ensure_data()

        threshold = self.config["thresholds"]["low_ctr"]

        # Get ads below threshold
        low_ads = df[df["ctr"] < threshold].copy()

        if low_ads.empty:
            return []

        # Group by creative message to find chronic underperformers
        # We explicitly cast to string/numeric for aggregation safety
        summary = (
            low_ads.groupby(["campaign_name", "creative_message"])
            .agg({"ctr": "mean", "spend": "sum"})
            .reset_index()
            .sort_values("spend", ascending=False)
        )

        return summary.head(5).to_dict(orient="records")

    def run(self, query: str) -> Dict[str, Any]:
        return {
            "summary_table": self.get_summary(),
            "low_performers": self.get_low_ctr_ads(),
        }
