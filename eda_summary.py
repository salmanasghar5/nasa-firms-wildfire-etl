import glob

import pandas as pd

files = sorted(glob.glob("wildfire_dataset_*.csv"))
if not files:
    raise SystemExit("No CSV found. Run Nasa_WildFire.ipynb first.")

df = pd.read_csv(files[-1])
print("File:", files[-1])
print("Total records:", len(df))
print("Dates:", df["acq_date"].min(), "to", df["acq_date"].max())

print("\nBrightness (Kelvin)")
print("  Average:", round(df["brightness"].mean(), 2))
print("  Median: ", round(df["brightness"].median(), 2))
print("  Lowest: ", df["brightness"].min())
print("  Highest:", df["brightness"].max())

print("\nRecords in each risk tier (%)")
print((df["risk_tier"].value_counts(normalize=True) * 100).round(1).to_string())

hottest = df.loc[df["brightness"].idxmax()]
print("\nHottest fire: Lat", hottest["latitude"], "Lon", hottest["longitude"])

north = (df["latitude"] > 0).mean() * 100
print("Fires north of the equator:", round(north, 1), "%")
