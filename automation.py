# ============================================
# Data Cleaning & Reporting Automation
# Author: Shravya
# ============================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_excel("data/employee_data.xlsx")

# Display first 5 rows
print("========== First 5 Rows ==========")
print(df.head())

# Dataset Information
print("\n========== Dataset Information ==========")
print(df.info())

# Missing Values
print("\n========== Missing Values ==========")
print(df.isnull().sum())

# Summary Statistics
print("\n========== Summary Statistics ==========")
print(df.describe(include='all'))

# ============================================
# Data Cleaning
# ============================================

print("\n========== Data Cleaning ==========")

# Fill missing numerical values with the median
df["PaymentTier"] = df["PaymentTier"].fillna(df["PaymentTier"].median())

df["ExperienceInCurrentDomain"] = df["ExperienceInCurrentDomain"].fillna(
    df["ExperienceInCurrentDomain"].median()
)

df["LeaveOrNot"] = df["LeaveOrNot"].fillna(df["LeaveOrNot"].mode()[0])

# Fill missing categorical values with the mode
df["EverBenched"] = df["EverBenched"].fillna(df["EverBenched"].mode()[0])

print("Missing values handled successfully!")

# Check duplicate rows
duplicate_rows = df.duplicated().sum()

print(f"Duplicate Rows Found: {duplicate_rows}")

# Remove duplicates
df = df.drop_duplicates()

print(f"Rows after removing duplicates: {len(df)}")

text_columns = ["Education", "City", "Gender", "EverBenched"]

for column in text_columns:
    df[column] = df[column].str.strip().str.title()

print("Text standardized successfully!")

df.to_excel("data/cleaned_employee_data.xlsx", index=False)

print("Cleaned dataset saved successfully!")

# ============================================
# Generate Cleaning Report
# ============================================

report = f"""
====================================
      DATA CLEANING REPORT
====================================

Original Rows              : 4653
Duplicate Rows Removed     : {duplicate_rows}
Rows After Cleaning        : {len(df)}

Missing Values Handled

PaymentTier                : Filled with Median
ExperienceInCurrentDomain  : Filled with Median
LeaveOrNot                 : Filled with Mode
EverBenched                : Filled with Mode

Text Standardization
-------------------------
Education
City
Gender
EverBenched

Cleaning Status : SUCCESS
"""

with open("reports/cleaning_report.txt", "w") as file:
    file.write(report)

print("Cleaning report generated successfully!")

# ============================================
# Chart 1 - Employees by City
# ============================================

city_counts = df["City"].value_counts()

plt.figure(figsize=(8,5))
city_counts.plot(kind="bar")

plt.title("Employees by City")
plt.xlabel("City")
plt.ylabel("Number of Employees")

plt.tight_layout()

plt.savefig("reports/employees_by_city.png")

plt.close()

print("Employees by City chart created.")

# ============================================
# Chart 2 - Employees by Education
# ============================================

education_counts = df["Education"].value_counts()

plt.figure(figsize=(7,5))
education_counts.plot(kind="bar")

plt.title("Employees by Education")
plt.xlabel("Education")
plt.ylabel("Count")

plt.tight_layout()

plt.savefig("reports/employees_by_education.png")

plt.close()

print("Education chart created.")

# ============================================
# Chart 3 - Employee Leave Distribution
# ============================================

leave_counts = df["LeaveOrNot"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    leave_counts,
    labels=["Stayed","Left"],
    autopct="%1.1f%%"
)

plt.title("Employee Leave Distribution")

plt.savefig("reports/leave_distribution.png")

plt.close()

print("Leave Distribution chart created.")