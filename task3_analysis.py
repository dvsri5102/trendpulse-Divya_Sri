import pandas as pd
import numpy as np
import json

df = pd.read_csv("data/trends_clean.csv")
print(df.head())

print(df.shape)

avg_score = df['score'].mean()
avg_comments = df['num_comments'].mean()

print("Average score:", avg_score)
print("Average num_comments:", avg_comments)

print(f"Highest Score: {np.mean(df['score'])}")
print(f"Highest Score: {np.median(df['score'])}")
print(f"Highest Score: {np.std(df['score'])}")

print(f"Highest Score: {np.max(df['score'])}")
print(f"Lowest Score: {np.min(df['score'])}")

top_category = df['category'].value_counts().idxmax()
print(f"Category with most stories: {top_category}")

max_idx = df['num_comments'].idxmax()

title = df.loc[max_idx, 'title']
comments = df.loc[max_idx, 'num_comments']

print("Title:", title)
print("Comments:", comments)

avg_score = df['score'].mean()
df['engagement'] = df['num_comments'] / (df['score'] + 1)
df['is_popular'] = df['score'] > avg_score

df.to_csv("data/trends_analysed.csv")
print("Saved to data/trends_analysed.csv")

