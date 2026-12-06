import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder first
os.makedirs("output", exist_ok=True)

# Load cleaned dataset (use "cleaned_student.csv" if it's in your main folder)
df = pd.read_csv("cleaned_student.csv")

# Set chart styles
sns.set_theme(style="whitegrid")

# Subject columns
subjects = ["MathScore", "ReadingScore", "WritingScore"]

# --- Graph 1: Average marks by subject ---
sub_avg = df[subjects].mean()

plt.figure(figsize=(8, 5))
sns.barplot(x=sub_avg.index, y=sub_avg.values)

for i, value in enumerate(sub_avg.values):
    plt.text(i, value + 1, f"{value:.2f}", ha="center")

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Avg Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("output/subject_analysis.png")
plt.show()

# --- Graph 2: Test Preparation vs Student Performance ---
test_avg = df.groupby("TestPrep")[subjects].mean()
test_avg.plot(kind="bar", figsize=(9, 5))

plt.title("Test Preparation vs Student Performance")
plt.xlabel("Test Preparation")
plt.ylabel("Avg Marks")
plt.ylim(0, 100)  # Fixed: comma instead of period
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/testprep_analysis.png")
plt.show()

# --- Graph 3: Gender-wise Academic Performance ---
gender_avg = df.groupby("Gender")[subjects].mean()
gender_avg.plot(kind="bar", figsize=(9, 5))

plt.title("Gender-wise Academic Performance")
plt.xlabel("Gender")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("output/gender_analysis.png")
plt.show()

# --- Graph 4: Correlation Analysis ---
correlation = df[subjects].corr()
print("\nCORRELATION MATRIX")
print(correlation)

plt.figure(figsize=(8, 6))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)
plt.title("Correlation Between Student Scores")
plt.tight_layout()
plt.savefig("output/correlation_heatmap.png")
plt.show()

# --- Graph 5: Study Hours vs Academic Performance ---
df["WklyStudyHours"] = df["WklyStudyHours"].astype("string").str.strip()
study_avg = df.groupby("WklyStudyHours")[subjects].mean()

print("\nSTUDY HOURS ANALYSIS")
print(study_avg)

study_chart = study_avg.reset_index().melt(
    id_vars="WklyStudyHours",
    var_name="Subject",
    value_name="AverageMarks"
)

if study_chart.empty:
    print("No valid study-hours data found.")
else:
    plt.figure(figsize=(10, 6))
    sns.barplot(
        data=study_chart,
        x="WklyStudyHours",
        y="AverageMarks",
        hue="Subject"
    )
    plt.title("Study Hours vs Academic Performance")
    plt.xlabel("Weekly Study Hours")
    plt.ylabel("Average Marks")
    plt.ylim(0, 100)
    plt.tight_layout()
    plt.savefig("output/study_hours_analysis.png")
    plt.show()

# --- Graph 6: Parental Education and Marks ---
df["AverageScore"] = (df["MathScore"] + df["ReadingScore"] + df["WritingScore"]) / 3
order = [
    "some high school",
    "high school",
    "some college",
    "associate's degree",
    "bachelor's degree",
    "master's degree"
]

result = df.groupby("ParentEduc")["AverageScore"].mean().reindex(order).round(2)
print("\nPARENTAL EDUCATION ANALYSIS")
print(result)

plt.figure(figsize=(8, 4))
sns.barplot(x=result.values, y=result.index)
plt.title("Average Score by Parental Education")
plt.xlabel("Average Score")
plt.ylabel("Parental Education")
plt.xlim(0, 100)
plt.tight_layout()
plt.savefig("output/parent_edu.png")
plt.show()

# --- Graph 7: Lunch Type Analysis ---
summary = df.groupby("LunchType")[["MathScore", "ReadingScore", "WritingScore", "AverageScore"]].mean().round(2)
print("\nLUNCH TYPE ANALYSIS")
print(summary)

means = df.groupby("LunchType")["AverageScore"].mean().round(2)
plt.figure(figsize=(7, 4))
sns.barplot(x=means.index, y=means.values)
plt.title("Average Score by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
plt.ylim(0, 100)
plt.tight_layout()
plt.savefig("output/lunch_type.png")
plt.show()

#correlation Analysis


#Calculation correlation
correlation=df[subjects].corr()

print("\n CORRELATION MATRIX")
print(correlation)

#create heatmap
plt.figure(figsize=(8,6))
sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)
plt.title("Correlation Between Student Scores")
plt.tight_layout()

#save heatmap
plt.savefig("output/correlation_heatmap.png")
plt.show()

#study hr vs academic performance

#clean category labels
df['WklyStudyHours']=(
    df["WklyStudyHours"].astype("string").str.strip()
)

#calculate avg using actual  dataset categories
study_avg=df.groupby("WklyStudyHours")[subjects].mean()

print("\nSTUDY HOURS ANALYSIS")
print(study_avg)

#convert into chart-friendly format
study_chart= study_avg.reset_index().melt(
    id_vars="WklyStudyHours",
    var_name="Subject",
    value_name="AverageMarks"
)

#stop i no valid data exists
if study_chart.empty: print("NO valid study-hours data found.")
else:
    plt.figure(figsize=(10,6))
    sns.barplot(
        data=study_chart,
        x="WklyStudyHours",
        y="AverageMarks",
        hue="Subject"
    )
    
    plt.title("Study hours vs Academic Performance")
    plt.xlabel('Weekly Study Hours')
    plt.ylabel('Average Marks')
    plt.ylim(0,100)
    
    plt.tight_layout()
    plt.savefig("output/study_hours_analysis.png")
    plt.show()
    
#parent  education and marks
df["AverageScore"]=(df["MathScore"]+df["ReadingScore"]+df["WritingScore"])/3
order=[
    "some high school",
    "high school",
    "some college",
    "associate's degree",
    "bachelor's degree",
    "master's degree"
]
#group by parental education aand final average score
result = df.groupby("ParentEduc")["AverageScore"].mean().reindex(order).round(2)
print(result)

#plot a simple bar chart
plt.figure(figsize=(8,4))
sns.barplot(x=result.values,y=result.index)
plt.title("Average Score by Parental Education")
plt.xlabel("Average Score")
plt.ylabel("Parental Education")
plt.tight_layout()
plt.savefig("output/parent_edu.png")

plt.show()


#lunch type analysis
#check counts and subject/overall averages by Lunch Type
summary=df.groupby("LunchType")[["MathScore","ReadingScore","WritingScore","AverageScore"]].mean().round(2)
print(summary)

#plot avg score by Lunch type
means=df.groupby("LunchType")["AverageScore"].mean().round(2)
plt.figure(figsize=(7,4))
sns.barplot(x=means.index,y=means.values)
plt.title("Average Score by Lunch Type")
plt.xlabel("Lunch Type")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("output/lunch_type.png")
plt.show()