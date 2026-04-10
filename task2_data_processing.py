import pandas as pd
import json

with open("data/trends_20260410.json","r") as file:
  data = json.load(file)


  df = pd.DataFrame(data)
  print(f"Before Cleaning DataFrame : {df.shape}")

df = df.drop_duplicates(subset=["post_id"])
print(f"After removing duplicates: {df.shape[0]}")

df = df.dropna(subset=["post_id", "title", "score"])
print(f"After removing nulls : {df.shape[0]}")

df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)

df = df[df["score"] >= 5]
print(f"After removing low scores: {df.shape[0]}")


df["title"] = df["title"].str.strip()

print(f"After cleaning Dataframe : {df.shape}")

df.to_csv("data/trends_clean.csv", index=False)
num_rows = len(df)
print(f"Saved {num_rows} rows to data/trends_clean.csv")

counts = df["category"].value_counts()

print("Stories per category:")
for category, count in counts.items():
    print(f"  {category:<15} {count}")

