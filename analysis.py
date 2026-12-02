import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

raw = Path("data/raw/pedestrian_counts.csv")
out = Path("outputs")
out.mkdir(exist_ok=True)

df = pd.read_csv(raw)

# The file stamps every row +00, but the clock matches Sydney local time.
df["timestamp"] = pd.to_datetime(df["Date"].str.slice(0, 19))
df["hour_local"] = pd.to_numeric(df["Hour"], errors="coerce")
df["TotalCount"] = pd.to_numeric(df["TotalCount"], errors="coerce")

by_hour = df.groupby("hour_local")["TotalCount"].mean()
by_loc = df.groupby("Location_Name")["TotalCount"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(9, 4))
by_hour.plot(kind="bar", ax=ax, color="#1f4e79")
ax.set_title("Sydney CBD pedestrian sensors: average count by hour")
ax.set_xlabel("Hour (Sydney local time)")
ax.set_ylabel("Average count")
fig.tight_layout()
fig.savefig(out / "avg_by_hour.png", dpi=150)

fig, ax = plt.subplots(figsize=(7, 4))
by_loc.plot(kind="barh", ax=ax, color="#c45c26")
ax.set_title("Average pedestrians by sensor")
ax.set_xlabel("Average count")
ax.set_ylabel("")
fig.tight_layout()
fig.savefig(out / "avg_by_location.png", dpi=150)

print("Saved outputs/avg_by_hour.png")
print("Saved outputs/avg_by_location.png")
print(by_loc.round(0).astype(int))