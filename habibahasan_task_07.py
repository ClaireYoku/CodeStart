# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Habiba Hasan
#  GitHub username : ClaireYoku
#  Date            : 10/12/26
#
#  ⚠ BEFORE YOU START
#  Practise the Session 07 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_07.py   (no spaces)
#                    e.g. ali_raza_task_07.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 FILES YOU NEED
#  Download students.csv from the CodeStart GitHub repo and
#  save it in the SAME folder as this file.
#  Install the libraries once, in the VS Code terminal:
#      pip install numpy pandas openpyxl   (Mac: pip3 install ...)
#  Using Google Colab? They are already installed: just upload
#  students.csv in the Files panel on the left.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  print(np.array([1, 2, 3]) * 2)
#     My prediction: [2, 4, 6] (Ccrrect!)
#
# 2)  print([1, 2, 3] * 2)
#     My prediction: TypeError
#     Correction: [1, 2, 3, 1, 2, 3] #Doubled the list.
#
# 3)  a = np.array([4, 8, 6])
#     print(a.mean())
#     My prediction: 6 (Correct!)
#
# 4)  a = np.array([5, 12, 8])
#     print(a[a > 6])
#     My prediction: [12 8] (Correct!)
#
# 5)  df = pd.read_csv("students.csv")
#     print(df.shape)
#     My prediction: (6, 5) (Correct!)
#
# 6)  print(df["marks"].max())
#     My prediction: 95 (Correct!)

# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should show the first rows, print the Python
# average, keep group B students with 80+, and sort by marks.
# It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.head) <-- specify number of rows
#
#     print(df["Python"].mean()) <-- 1. column names are case-sensitive  2. Double brackets
#
#     top = df[df["python"] >= 80 and df["group"] == "B"] <-- and should be & and each condition should be in brackets
#     ranked = df.sort_values("python", ascending=false)
#
# Hint: one bug gives no error at all. It just prints
# something strange.
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

df = pd.read_csv("students.csv")
print(df.head(1))

print(df["python"].mean())

top = (df["python"] >= 80) & (df["group"] == "B")
ranked = df.sort_values("python", ascending=False)
print(df[top]["name"].tolist())
print(ranked["name"].tolist())

# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
# Using students.csv:
#   1. Print the average attendance, rounded to 2 decimals
#   2. Print the students with attendance below 80
#   3. Add a column "passed" that is True when python >= 50
#   4. Save everything to results.csv (index=False)
#
# Expected output:
#   Average attendance: 85.83
#      name  attendance
#   2  Omar          75
#   4  Zain          70
#   Saved results.csv
#
# Bonus: print the average attendance of each group using
# groupby.
#
# Write your code below:

print("Average attendance:", round(df["attendance"].mean(), 2))
blw = df["attendance"] <= 80
print(df[blw])
df.to_csv("results.csv", index=False)
print("Saved to results.csv")

##Bonus!

print(df.groupby("group")["attendance"].mean())

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
# 1. Make a NumPy array of 8 marks (any values out of 100).
# 2. Print the mean, max and min.
# 3. Print only the marks ABOVE the mean (use a mask).
# 4. Count how many marks are 80 or more.
# 5. Add 5 bonus marks to every student and print the new array.
#
# Example with [72, 95, 64, 88, 45, 81, 77, 90]:
#   Mean: 76.5   Max: 95   Min: 45
#   Above mean: [95 88 81 77 90]
#   80 or more: 4
#   With bonus: [ 77 100  69  93  50  86  82  95]
#
# Write your code below:

arr = np.array([45, 67, 89, 80, 99, 12, 78, 32])
print("Mean:", arr.mean(), " Max:", arr.max(), " Min:", arr.min())
print("Above mean:", arr[arr >= arr.mean()])
print("80 or more:", (arr >= 79).sum())
print(arr + 5)

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#     My prediction: 11, 22, 33 (Correct!)
#
# 2)  a = np.array([4, 7, 9, 2])
#     print(a[a % 2 == 0])
#     My prediction: 4, 2 (Correct!)
#
# 3)  print(np.arange(1, 6))
#     My prediction: 1, 2, 3, 4, 5 (Correct!)
#
# 4)  df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
#     print(df.shape)
#     My prediction: 3, 3
#     Correction, Only two columns: x and y
#
# 5)  print(df["y"].sum())
#     My prediction: 15 (Correct!)
#
# 6)  print(len(df[df["x"] > 1]))
#     My prediction: 2 (Correct!)

# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should print the table's size, print the Python
# average, keep students with attendance above 80 AND python
# above 60, and save them to good.csv. It has 4 bugs.
#
#     df = pd.read_csv("students.csv")
#     print(df.shape()) <-- No brackets
#
#     avg = df["python"].mean <-- missing brackets
#     print("Average:", avg)
#
#     good = df[df["attendance"] > 80 & df["python"] > 60] <-- each condition in brackets
#     good.to_csv("good.csv", index=false) <-- "F" capital
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

df = pd.read_csv("students.csv")
print(df.shape)
avg = df["python"].mean()
print("Average:", avg)

good = df[(df["attendance"] > 80) & (df["python"] > 60)] 
good.to_csv("good.csv", index=False)

# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
# Load students.csv and answer each question with code:
#   1. How many rows and columns? Show the first 3 rows.
#   2. Who is the topper in python? (name and marks)
#   3. What is the average of python and of biology?
#   4. How many values are missing in each column?
#   5. What is the average python mark of each group?
#   6. Add a "grade" column using your get_grade() function
#      from Task 06 and .apply()
#   7. Sort by python, highest first, and save the result to
#      class_report.xlsx (index=False)
#
# Some expected answers:
#   (6, 5)
#   Topper: Sara 95
#   Group averages: A 60.3, B 88.0
#
# Write your code below:

sv = pd.read_csv("students.csv")
print("Question#1!")
print("How many rows and columns? (r, c):", sv.shape)
print("First three rows:")
print(sv.head(3))

print("Question#2!")
print("Who is the topper in python?")
print(sv[["name", "python"]].max())

print("Question#3!")
print("Average of python marks:", sv["python"].mean())
print("Average of python marks:", sv["biology"].mean())

print("Question#4!")
print("How many values are missing in each column?")
print("Name:", sv["name"].isnull().sum())
print("Group:", sv["group"].isnull().sum())
print("Python:", sv["python"].isnull().sum())
print("Biology:", sv["biology"].isnull().sum())
print("Attendance:", sv["attendance"].isnull().sum())

print("Question#5!")
print("What is the average python mark of each group?")
print(sv.groupby("group")["python"].mean())

print("Question#6!")
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80 and marks <= 90:
        return "B"
    elif marks >= 70 and marks <= 80:
        return "C"
    elif marks >= 50 and marks <= 70:
        return "D"
    else:
        return "F"
sv["grade"] = sv["python"].apply(get_grade)
print(sv)

print("Question#7!")
sv.sort_values("python", ascending=False)
sv.to_excel("class_report.xlsx", index=False)
print("Saved to class_report.xlsx!")

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Make a small dataset from YOUR subject, with at least
# 6 rows and 3 columns. Either:
#   - create a CSV file in Excel or a text editor, or
#   - build a DataFrame from a dictionary (Session 05!)
#
# Ideas: lab readings (sample, temperature, pH), plant growth
# (plant, week, height), patient data (age, weight, BP),
# sales (item, city, units).
#
# Then:
#   1. Show it with head() and describe()
#   2. Filter rows with one condition
#   3. Sort by one column
#   4. Use groupby (if you have a category column)
#   5. Save your result to a CSV or Excel file
# Add a comment above each step saying what it shows.
#
# Write your code below:
 
# Reads the csv file
ct = pd.read_csv("clinical_trial.csv")
# Shows the first four rows
print(ct.head(4))
# Describes all numerical rows up to two decimal places
print(round(ct.describe(), 2))

# Categorizes patients by age
teens = (ct["Age"] >=11) & (ct["Age"] <=20)
y_adults = (ct["Age"] >=19) & (ct["Age"] <=30)
s_adults = (ct["Age"] >=30) & (ct["Age"] <=40)
print("                          #Teens#")
print(ct[teens])
print("                       #Young Adults#")
print(ct[y_adults])
print("                      #Seasoned Adults#")
print(ct[s_adults])

# Shows how many patients were given treatment/placebo
print(ct.groupby("Group")["Name"].count())

# Saves to a csv file
ct.to_csv("ct_results.csv", index=False)