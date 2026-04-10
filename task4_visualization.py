import os
import matplotlib.pyplot as plt
import pandas as pd

if not os.path.exists("outputs"):
    os.makedirs("outputs")

df = pd.read_csv("data/trends_analysed.csv")

df_sorted = df.sort_values(by='score', ascending=False)
top10 = df_sorted.head(10)

titles = []
for title in top10['title']:
    if len(title) > 50:
        short_title = title[:50] + "..."
    else:
        short_title = title
    titles.append(short_title)


plt.figure()
plt.barh(titles, top10['score'])
plt.xlabel("Score")
plt.ylabel("Story Title")
plt.title("Top 10 Stories by Score")
plt.gca().invert_yaxis()


plt.savefig("outputs/chart1_top_stories.png")
plt.close()


category_counts = df['category'].value_counts()

categories = []
counts = []

for cat in category_counts.index:
    categories.append(cat)
    counts.append(category_counts[cat])

plt.figure()
plt.bar(categories, counts)
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Stories per Category")

plt.savefig("outputs/chart2_categories.png")
plt.close()

popular = df[df['is_popular'] == True]
not_popular = df[df['is_popular'] == False]

plt.figure()
plt.scatter(popular['score'], popular['num_comments'], label='Popular')
plt.scatter(not_popular['score'], not_popular['num_comments'], label='Not Popular')

plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()

plt.savefig("outputs/chart3_scatter.png")
plt.close()


fig, axes = plt.subplots(1, 3)

axes[0].barh(titles, top10['score'])
axes[0].set_title("Top Stories")
axes[0].invert_yaxis()

axes[1].bar(categories, counts)
axes[1].set_title("Categories")

axes[2].scatter(popular['score'], popular['num_comments'], label='Popular')
axes[2].scatter(not_popular['score'], not_popular['num_comments'], label='Not Popular')
axes[2].legend()
axes[2].set_title("Score vs Comments")

plt.suptitle("TrendPulse Dashboard")

plt.savefig("outputs/dashboard.png")
plt.close()

print("All charts created successfully!")