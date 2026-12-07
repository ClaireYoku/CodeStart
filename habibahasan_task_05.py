# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Habiba Hasan
#  GitHub username : ClaireYoku
#  Date            : 07/12/26
#
#  ⚠ BEFORE YOU START
#  Practise the Session 05 examples and the Week 3 Reference
#  Guide first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_05.py   (no spaces)
#                    e.g. ali_raza_task_05.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 4 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# Write your prediction for each snippet. Then copy the code
# below, run it, and check.
#
# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2 (Correct!)
#
# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0 (Correct!)
#
# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: 9 (Correct!)
#
# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 1 (Correct!)
#
# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3 (Correct!)
#
# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: {1, 2, 3} (Correct!)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
# This program should print Ali's marks, add Omar with 64,
# print every name with its marks, and add 5 to a SET called
# seen. It has 4 bugs.
#
#     marks = {"Ali": 72, "Sara": 95}
#     print(marks["ali"]) <-- Keys are case-sensitive.
#     marks.append("Omar", 64) <--.append is not a method for dictionaries.
#
#     for name, m in marks: <-- You need to use .items() to go through key-value pairs.
#         print(name, m)
#
#     seen = {} <-- {} creates a dictionary, not a set. 
#     seen.add(5)
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])
marks["Omar"] = 64

for name, m in marks.items():
    print(name, m)

seen = set({})
seen.add(5)

# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
# Write a program that:
#   1. Asks for a sentence
#   2. Makes it lowercase and splits it into words
#   3. Counts each word with a dictionary and .get()
#   4. Prints each word and its count
#   5. Prints how many UNIQUE words there are (use a set)
#
# Example:
#   Sentence: The cat and the hat
#   the: 2
#   cat: 1
#   and: 1
#   hat: 1
#   Unique words: 4
#
# Bonus: also print the most common word.
#
# Write your code below:

s = input("Enter a sentence: ").lower()
sss = s.split() 
dic = {}
for i in sss:
    dic[i] = dic.get(i, 0) + 1
    
for word, c in dic.items():
    print(f"{word}: {c}")

print("Unique words:", len(dic))

mc = max(dic, key=dic.get)
print("Most common:", mc)

# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
# 1. Make a dictionary of 5 students and their marks.
# 2. Add a 6th student.
# 3. Update one student's marks.
# 4. Delete one student (use del or pop).
# 5. Print every student and marks using .items().
# 6. Print the topper (name and marks) and the class average.
#
# Example (last two lines):
#   Topper: Sara (95)
#   Average: 78.5   (yours will depend on your marks)
#
# Write your code below:

stu = {"Osama": 97, "Maria": 98, "Saira": 87, "Namra": 95, "Habiba": 92}
print(f"Dictionary ({(len(stu))} students):", stu)
stu["Rashid"] = 100
print(f"Dictionary ({(len(stu))} students):", stu)
stu["Saira"] = 98
print(f"Dictionary ({(len(stu))} students):", stu)
del stu["Habiba"]
print(f"Dictionary ({(len(stu))} students):", stu)
for name, m in stu.items():
    print(f"{name}: {m}")
topper = max(stu, key=stu.get)
print(f"Topper: {topper} ({stu[topper]})")
sm = sum(stu.values())
print("Average:", sm / len(stu))

# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# Write your prediction first, then run the code to check.
# If your prediction was wrong, write one line explaining why.
#
# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ["a", "b"]
#
# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {"a": 1, "b": 1}
#
# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True, True
#     Correction: in function looks for key, not value
#
# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 4
#     Correction: 3 because the second 3 is a duplicate and duplicates are never counted in sets. I knew this but I didn't notice the duplicate so I got it wrong :')
#
# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: {2, 3}
#
# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80

# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
# This program should count how many times each fruit
# appears, print the counts, and print the unique fruits
# in sorted order. It has 4 bugs.
#
#     fruits = ["apple", "mango", "apple", "kiwi"]
#     count = {}
#     for f in fruits:
#         count[f] = count[f] + 1 <-- keyError: count[f] returns 'apple'
#
#     for fruit, n in count.item(): <-- AttributeError: .items(), not .item()
#         print(fruit, n)
#
#     unique = set(fruits)
#     print(unique[0]) <-- TypeError: set has no positions so it can't be indexed
#     print(sorted(unique) <-- SyntaxError: missing bracket
#
# Write the fixed program below, and add a comment next to
# each fix explaining the bug.

fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1 #keyError: count[f] returns 'apple'
#
for fruit, n in count.items(): #AttributeError: .items(), not .item()
    print(fruit, n)
#
unique = set(fruits) #TypeError: set has no positions so it can't be indexed
print(sorted(unique)) #SyntaxError: missing bracket

# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
# Write a menu that repeats (while True):
#   1. Add contact     -> ask for a name and number, save it
#   2. Search contact  -> ask for a name; use .get() to print
#                         the number or "Not found"
#   3. Delete contact  -> remove it (print a message if it
#                         isn't there)
#   4. Show all        -> print every name and number
#   5. Quit            -> break
#
# Example:
#   1) Add  2) Search  3) Delete  4) Show  5) Quit
#   Choose: 1
#   Name: Ali
#   Number: 0300-1234567
#   Choose: 2
#   Name: Sara
#   Not found
#
# Write your code below:

contacts = {}
while contacts != False:
    print("1) Add  2) Search  3) Delete  4) Show  5) Quit")
    ch = int(input("Choose: "))
    if ch == 1:
        addc = input("Add a contact (name): ")
        num = int(input("Add a contact (number): "))
        contacts[addc] = num
        print(contacts)

    elif ch == 2:
        ccc = input("Search contact: ")
        if ccc in contacts:
            print(contacts.get(ccc))
        else:
            print("Not found")

    elif ch == 3:
        rc = input("Remove a contact: ")
        if rc in contacts:
            del contacts[rc]
            print("Contact deleted")
        else:
            print("No such contact")

    elif ch == 4:
        print(contacts)

    elif ch == 5:
        break

# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Solve a small problem from YOUR field using dictionaries or
# sets. Choose ONE option (or create your own):
#
#   Option A: Base counter
#     Ask for a DNA sequence. Count A, T, G and C with a
#     dictionary and print each count.
#     Example: ATGCAT -> {'A': 2, 'T': 2, 'G': 1, 'C': 1}
#
#   Option B: Compare two species lists
#     Make two sets of species found at two sites. Print the
#     species found at both sites, at only site 1, and the
#     total number of different species.
#
#   Option C: Your own idea
#     Any problem from your subject that uses a dict or set.
#     Describe it in a comment first.
#
# Write your code below:

sdic = {}
seq = input("Insert DNA sequence: ").upper()

for ii in seq:
    if ii != "A" and ii != "G" and ii != "C" and ii != "T":
        print("Invalid sequence")
        break
    else:
        continue
        
aseq = seq.count("A")
tseq = seq.count("T")
gseq = seq.count("G")
cseq = seq.count("C")
sdic["A"] = aseq
sdic["T"] = tseq
sdic["G"] = gseq
sdic["C"] = cseq
print(sdic)