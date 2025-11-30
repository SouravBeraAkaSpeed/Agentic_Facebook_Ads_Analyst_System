import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate():
    # Simulate 60 days of data
    dates = pd.date_range(end=datetime.now(), periods=60)
    data = []

    creatives = [
        "Shop the summer sale - 50% off",
        "Best rated shoes in 2024",
        "Don't miss out - Limited stock",
        "Free shipping on orders over $50",
    ]

    for date in dates:
        # Simulate a ROAS crash in the last 2 weeks due to Creative Fatigue
        is_recent = (datetime.now() - date).days < 14

        for i in range(3):  # 3 Ad sets
            impressions = np.random.randint(1000, 10000)

            # Base metrics
            ctr = 0.015
            cpm = 20.0

            # Degradation logic
            if is_recent:
                ctr = 0.008  # CTR Drops
                cpm = 25.0  # CPM Rises slightly

            clicks = int(impressions * ctr)
            spend = (impressions / 1000) * cpm
            purchases = int(clicks * 0.05)  # 5% CVR
            revenue = purchases * 60  # $60 AOV

            data.append(
                {
                    "date": date,
                    "campaign_name": "Prospecting_USA",
                    "adset_name": f"AdSet_{i}",
                    "creative_message": creatives[i % len(creatives)],
                    "spend": round(spend, 2),
                    "impressions": impressions,
                    "clicks": clicks,
                    "purchases": purchases,
                    "revenue": revenue,
                    "ctr": round(ctr, 4),
                    "roas": round(revenue / spend, 2) if spend > 0 else 0,
                }
            )

    pd.DataFrame(data).to_csv("data/synthetic_fb_ads_data.csv", index=False)
    print("✅ Synthetic Data Generated")


if __name__ == "__main__":
    generate()
