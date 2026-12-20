import pandas as pd
import os

df=pd.read_csv("student_score.csv") 

#Display first 5 record
print("\n FIRST FIVE")
print(df.head())

#Original dataset
print("ORIGINAL DATASET")
print(df.shape)  

# Checks missing values
print("\nMISSING VALUES")
print(df.isnull().sum()) 

#Checks the duplicate values
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum()) 

#Checks data types 
print("\nDATA TYPES")
print(df.dtypes) 

#Check unnamed column
print("\nUNNAMED COLUMN")
print(df["Unnamed: 0"].head())

# Check sibling values
print("\nSIBLING VALUES")
print(df["NrSiblings"].value_counts(dropna= False)) #value_counts() count the unique values

#creating clean data

#Remove the unwanted column
df=df.drop(columns=["Unnamed: 0"])

#check remaining columns
print("\nCLEANED COLUMN")
print(df.columns.tolist())



#fill missing values
for col in df.select_dtypes(include="number").columns:
    df[col]=df[col].fillna(df[col].median())
#Fill categorical columns with unknown 
for col in df.select_dtypes(include=["object","str"]).columns:
    df[col]=df[col].fillna("Unknown")  #fillna is used to fill the missing values
    

#verify the missing value
print("\nREMAINING MISSING VALUES")
print(df.isnull().sum())

#Replace the WklyStudyHours value
df["WklyStudyHours"]=df["WklyStudyHours"].replace("05-Oct","5-10")

#Verify the changes value
print(df["WklyStudyHours"].head())

#create output directory 
os.makedirs("output", exist_ok=True)

#Save cleaned dataset
df.to_csv("output/cleaned_student.csv", index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY")
print("\nCONCLUSION DRAWN AFTER CLEANING:\n All the unnamed columns have been removed from the dataset.\nAll the missing values has been replaced or filled.\nAll the missleading values has been corrected.")
print("\nFinal shape:", df.shape)
