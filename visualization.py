import pandas as pd
import matplotlib.pyplot as plt
import os 
import seaborn as sns 

#load cleaned dataset
df=pd.read_csv("output/cleaned_student.csv")

#Create output folder
os.makedirs("output", exist_ok=True)

#Set chart styles
sns.set_theme(style="whitegrid")

#Subject columns
subjects = [
    "MathScore",
    "ReadingScore",
    "WritingScore"
]

#Calculating avg marks
sub_avg= df[subjects].mean()

#Create bar chart
#subject- marks analysis graph
plt.figure(figsize=(8,5)) #create the chart area
sns.barplot(
    x=sub_avg.index,
    y=sub_avg.values
) #creates a barchart

#Display values above bars
for i, value in enumerate(sub_avg.values):
    plt.text(i,
             value + 1,
             f"{value:.2f}",
             ha="center"
             )
plt.title("\nAverage marks by subject") #adds the chart title
plt.xlabel("\nSubjects") #adds the x-axis label
plt.ylabel("\nAvg marks") #adds the y-axis label
plt.ylim(0,100)
plt.tight_layout()

#save chart
plt.savefig("output/subject_analysis.png")
plt.show()
plt.close() 

#Test Preparation graph
test_avg=df.groupby("TestPrep")[subjects].mean()
test_avg.plot( kind="bar", figsize=(9,5))

plt.title("\nTest Preparation vs student Performance")
plt.xlabel("\nTest preparation")
plt.ylabel("\nAvg marks")
plt.ylim(0,100)
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("output/testprep_analysis.png") #saves th chart as an image
plt.show()
plt.close() 

#Gender Analysis Graph
gender_avg= df.groupby("Gender")[subjects].mean()
gender_avg.plot(
    kind="bar",figsize=(9,5)
)
plt.title("\nGender-wise Academic Perforamce")
plt.xlabel("\nGender")
plt.ylabel("\nAverage Marks")
plt.ylim(0,100)
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("output/gender_analysis.png")
plt.show()
plt.close() 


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
plt.title("\nCorrelation Between Student Scores")
plt.tight_layout()

#save heatmap
plt.savefig("output/correlation_heatmap.png")
plt.show()
plt.close() 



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
if study_chart.empty: print("\nNO valid study-hours data found.")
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
    plt.close() 

    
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
result = df.groupby("ParentEduc")["AverageScore"].mean().reindex(order).round(2) #Reindex is ued to arrange the categories in a particular order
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
plt.close() 



#lunch type analysis
#check counts and subject/overall averages by Lunch Type
print("\n LUNCH TYPE STUDENT COUNT")
print(df["LunchType"].value_counts())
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
plt.close() 



#Grade distribution graph
print("\n GRADE DISTRIBUTION ")
#calaculate the total marks
df["TotalMarks"]=df[["MathScore","ReadingScore","WritingScore"]].sum(axis=1)
df["Percentage"]=(df["TotalMarks"])/300*100

df["Grade"]= pd.cut(
    df["Percentage"],
    bins=[0,40,50,60,70,80,90],
    labels=["Fail","D","C","B","A","A+"],
    include_lowest=True

)

plt.figure(figsize=(8,5))

sns.countplot(data=df,x="Grade")

plt.title("Student Grade Distribution")
plt.xlabel("Grades")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("output/grade_distribution.png")
plt.show()
plt.close() 


#Pass vs Fail analysis Graph
df["Result"]=df["Percentage"].apply(#apply function is used to apply a given function to every value in pandas series
    lambda x:"Pass" if x>=40 else "Fail"
)#Lambda function is used to write a function without using "def" Keyword
result_count=df["Result"].value_counts()
print("\nPASS AND FAIL COUNT")
print(result_count) #value_count function is used to tell how many times a values appeared in the column

#Create a graph
plt.figure(figsize=(7,5))
sns.barplot(
    x=result_count.index,
    y=result_count.values
)

plt.title("Pass vs Fail Student Distribution")
plt.xlabel("Result")
plt.ylabel("Number of Students")

plt.tight_layout()
plt.savefig("output/pass_fail_analysis.png")
plt.show()


#Marks Distribution Histogram
plt.figure(figsize=(8,5))

sns.histplot(
    data=df,
    x="AverageScore",
    bins=10,
    kde=True
)

plt.title("Student Marks Distribution")
plt.xlabel("Average Marks")
plt.ylabel("Number of Students")

plt.tight_layout()

plt.savefig("output/marks_distribution.png")

plt.show()
plt.close()


#Subject-wise Box Plot
plt.figure(figsize=(8,5))
sns.boxplot(
    data=df[subjects]
)

plt.title("Subject-Wise Marks Distribution")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.ylim(0,100) #ylim is used to set the range of y-axis

plt.tight_layout()
plt.savefig("output/subject_boxplot.png")
plt.show()
plt.close()


#Maths Vs Reading Performance
plt.figure(figsize=(8,5))
sns.scatterplot(
    data=df,
    x="MathScore",
    y="ReadingScore"
)

plt.title("Math vs Reading Performance")
plt.xlabel("Math Marks")
plt.ylabel("Reading Marks")
plt.ylim(0,100)
plt.xlim(0,100)
plt.show()
plt.close()
