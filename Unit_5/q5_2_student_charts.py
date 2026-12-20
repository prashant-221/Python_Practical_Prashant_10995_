# Name: Prashant | Roll No: 10995 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(11)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25
df = pd.DataFrame(rng.integers(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"
df["Grade"] = df["Percentage"].apply(grade)

averages = df[subjects].mean()
print(df.head(), "\n")
print("Subject averages:\n", averages.round(2), "\n")
print("Grade distribution:\n", df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2"]
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject"); ax.set_xlabel("Subject"); ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100); ax.grid(axis="y", linestyle="--", alpha=0.5); ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
wedges, *_ = ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode,
                    shadow=True, startangle=90, colors=plt.cm.Set2.colors)
ax.set_title("Grade Distribution (%)")
ax.legend(wedges, counts.index, title="Grade", loc="center left", bbox_to_anchor=(1, 0.5))
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages"); ax.set_xlabel("Percentage"); ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5); ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
