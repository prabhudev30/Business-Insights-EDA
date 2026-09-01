import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("marketing_campaign_dataset.xlsx")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df["CTR"] = (
    df["Clicks"] /
    df["Impressions"].replace(0, pd.NA)
) * 100

df["Estimated_Conversions"] = (
    df["Clicks"] *
    df["Conversion_Rate"]
)

df["Estimated_Return"] = (
    df["Acquisition_Cost"] *
    df["ROI"]
)

df["Cost_Per_Click"] = (
    df["Acquisition_Cost"] /
    df["Clicks"].replace(0, pd.NA)
)

channel = df.groupby("Channel_Used").agg(
    Avg_ROI=("ROI", "mean"),
    Avg_Conversion_Rate=("Conversion_Rate", "mean"),
    Avg_CTR=("CTR", "mean"),
    Avg_Engagement=("Engagement_Score", "mean")
).sort_values("Avg_ROI", ascending=False)

print("\nCHANNEL PERFORMANCE")
print(channel)

print("\nBEST ROI CHANNEL:")
print(channel["Avg_ROI"].idxmax())

print("\nBEST CONVERSION CHANNEL:")
print(channel["Avg_Conversion_Rate"].idxmax())

print("\nBEST ENGAGEMENT CHANNEL:")
print(channel["Avg_Engagement"].idxmax())

print("\nACQUISITION COST VS ROI CORRELATION:")
print(df["Acquisition_Cost"].corr(df["ROI"]))