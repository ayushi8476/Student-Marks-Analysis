import pandas as pd

#Load the dataset
df=pd.read_csv("output/cleaned_student.csv")

print("\nDATASET LOADED SUCCESSFULLY")
print(df.head())

#define subject column
subjects = [
    "MathScore",
    "ReadingScore",
    "WritingScore"
]

#Calculate total marks
df["TotalMarks"]= df[subjects].sum(axis=1)

#Calculate percentage
df["Percentage"]=(df["TotalMarks"]/300)*100

#student performance
print("\nSTUDENT PERFORMANCE")
print(df[["TotalMarks","Percentage"]].head())

#Calculate subject avg
subject_avg=df[subjects].mean()
print("\nSUBJECT-WISE AVERAGE MARKS")
print(subject_avg)

#Find highest and lowest performing subjects
print("\nHIGHEST AVG SUBJECT:")
print(subject_avg.idxmax()) #Index position of maximun value


print("\nLOWEST AVG SUBJECT:")
print(subject_avg.idxmin()) #index position of the minimun value

#Highest performing student
print("\nHIGHEST PERFORMING STUDENT")
print(df.loc[df["TotalMarks"].idxmax()])

#Lowest performing student
print("\nLowest PERFORMING STUDENT")
print(df.loc[df["TotalMarks"].idxmin()])


#groupwise performance
gp=df.groupby("Gender")[subjects].mean()
print("\nGENDER-WISE PERFORMANCE")
print(gp)


#overall performance by Study Hours
st=df.groupby("WklyStudyHours")[subjects].mean()
print("\nSTUDY HOURS ANALYSIS")
print(st)

#Parental Education analysis
parent=df.groupby("ParentEduc")[subjects].mean()
print("\nPARENT EDUCATION ANALYSIS")
print(parent)

#Lunch Type analysis
lunch=df.groupby("LunchType")[subjects].mean()
print("\nLUNCH TYPE ANALYSIS")
print(lunch)

#Performance Based on Test Preparation
test=df.groupby("TestPrep")[subjects].mean()
print("\nTEST PREPARATION ANALYSIS:")
print(test)

#Correlation analysis
corr=df[subjects].corr()
print("\nSUBJECT CORRELATION")
print(corr)

#Grade distribution
df["Grade"]= pd.cut(
    df["Percentage"],
    bins=[0,40,50,60,70,80,90],
    labels=["Fail","D","C","B","A","A+"],
    include_lowest=True

)
print("\nGRADE ANALYSIS")
print(df["Grade"].value_counts().sort_index())


#Overall statistical analysis
print("\nOVERALL STATISTICS")
print(df[subjects].describe()) #Summary of dataset
