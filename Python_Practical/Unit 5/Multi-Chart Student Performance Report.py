import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create DataFrame of 20 students across 5 subjects
np.random.seed(42)
subjects = ["Math", "Physics", "Chemistry", "English", "CS"]
students = [f"S{i:02d}" for i in range(1, 21)]

scores = np.random.randint(35, 100, size=(20, 5))
df = pd.DataFrame(scores, columns=subjects)
df.insert(0, "Student", students)

# 2. Compute Total, Percentage, Grade & Subject Averages
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = (df["Total"] / (len(subjects) * 100)) * 100

def get_grade(pct):
    if pct >= 85:
        return "A"
    elif pct >= 70:
        return "B"
    elif pct >= 55:
        return "C"
    elif pct >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
sub_avg = df[subjects].mean()

print(df[["Student", "Total", "Percentage", "Grade"]])
print("\nSubject Averages:\n", sub_avg.round(2))

# Chart (a): Colored Bar Chart of Subject Averages with Value Labels
plt.figure(figsize=(8, 5))
colors = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f"]
bars = plt.bar(sub_avg.index, sub_avg.values, color=colors, label="Average Marks")
for bar in bars:
    h = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, h + 1, f"{h:.1f}", ha="center", va="bottom", fontweight="bold")

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.ylim(0, 105)
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

# Chart (b): Pie Chart of Grade Distribution with Exploded Top Slice
grade_counts = df["Grade"].value_counts()
explode = [0.1 if i == 0 else 0 for i in range(len(grade_counts))]

plt.figure(figsize=(7, 5))
plt.pie(
    grade_counts.values,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=140,
    explode=explode,
    shadow=True,
)
plt.title("Student Grade Distribution")
plt.legend(grade_counts.index, title="Grades", loc="best")
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

# Chart (c): Histogram of Overall Percentages
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=6, color="#4e79a7", edgecolor="black", alpha=0.8, label="Students")
plt.axvline(df["Percentage"].mean(), color="red", linestyle="--", linewidth=1.5, label=f"Mean ({df['Percentage'].mean():.1f}%)")
plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Percentage (%)")
plt.ylabel("Number of Students")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()

print("\nSaved: subject_averages.png, grade_distribution.png, percentage_histogram.png")