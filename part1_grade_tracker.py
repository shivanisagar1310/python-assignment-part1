#Task 1 Data Parsing & Profile Cleaning
# Raw student data
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

# Processing each student
for student in raw_students:
    # Clean name
    name = student["name"].strip().title()
    
    # Convert roll to int
    roll = int(student["roll"])
    
    # Convert marks string to list of integers
    marks = [int(m.strip()) for m in student["marks_str"].split(",")]
    
    # Store cleaned data
    cleaned_student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    cleaned_students.append(cleaned_student)
    
    # Validate name (only alphabets in each word)
    is_valid = all(word.isalpha() for word in name.split())
    
    if is_valid:
        print(f"{name} → ✓ Valid name")
    else:
        print(f"{name} → ✗ Invalid name")
    
    # Print profile card
    print("=" * 32)
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks   : {marks}")
    print("=" * 32)
    print()

# Find student with roll number 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("Special Output for Roll 103:")
        print(student["name"].upper())
        print(student["name"].lower())


#Task 2 - Marks Analysis Using Loops & Conditionals

student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# 1. Print subject + marks + grade
print(f"\nStudent: {student_name}")
print("\nSubject-wise Performance:")

for subject, mark in zip(subjects, marks):
    if 90 <= mark <= 100:
        grade = "A+"
    elif 80 <= mark <= 89:
        grade = "A"
    elif 70 <= mark <= 79:
        grade = "B"
    elif 60 <= mark <= 69:
        grade = "C"
    else:
        grade = "F"
    
    print(f"{subject}: {mark} → Grade {grade}")

# 2. Calculations
total = sum(marks)
average = round(total / len(marks), 2)

# Highest & lowest
max_mark = max(marks)
min_mark = min(marks)

max_index = marks.index(max_mark)
min_index = marks.index(min_mark)

print("\nSummary:")
print(f"Total Marks     : {total}")
print(f"Average Marks   : {average}")
print(f"Highest Subject : {subjects[max_index]} ({max_mark})")
print(f"Lowest Subject  : {subjects[min_index]} ({min_mark})")

# 3. While loop for adding subjects
new_count = 0

while True:
    subject = input("\nEnter subject name (or type 'done' to stop): ")
    
    if subject.lower() == "done":
        break
    
    marks_input = input("Enter marks (0-100): ")
    
    try:
        marks_value = int(marks_input)
        
        if 0 <= marks_value <= 100:
            subjects.append(subject)
            marks.append(marks_value)
            new_count += 1
        else:
            print("⚠️ Marks must be between 0 and 100. Try again.")
    
    except ValueError:
        print("⚠️ Invalid input. Please enter numeric marks.")

# Final output
updated_average = round(sum(marks) / len(marks), 2)

print("\nFinal Update:")
print(f"New subjects added : {new_count}")
print(f"Updated Average    : {updated_average}")

# Task 3 — Class Performance Summary

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

results = []
pass_count = 0
fail_count = 0

# Process each student
for name, marks in class_data:
    avg = round(sum(marks) / len(marks), 2)
    
    status = "Pass" if avg >= 60 else "Fail"
    
    if status == "Pass":
        pass_count += 1
    else:
        fail_count += 1
    
    results.append((name, avg, status))

# Print formatted table
print("\nClass Performance Report")
print("-" * 40)
print(f"{'Name':<18} | {'Average':<7} | {'Status'}")
print("-" * 40)

for name, avg, status in results:
    print(f"{name:<18} | {avg:^7} | {status}")

print("-" * 40)

# Class topper
topper = max(results, key=lambda x: x[1])

# Class average
class_avg = round(sum(r[1] for r in results) / len(results), 2)

# Final summary
print("\nSummary:")
print(f"Passed Students : {pass_count}")
print(f"Failed Students : {fail_count}")
print(f"Class Topper    : {topper[0]} ({topper[1]})")
print(f"Class Average   : {class_avg}")



# Task 4 — String Manipulation Utility

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# 1. Strip whitespace
clean_essay = essay.strip()
print("\n1. Clean Essay:")
print(clean_essay)
print()

# 2. Convert to Title Case
title_case = clean_essay.title()
print("2. Title Case:")
print(title_case)
print()

# 3. Count occurrences of "python"
count_python = clean_essay.count("python")
print("3. Count of 'python':")
print(count_python)
print()

# 4. Replace "python" with "Python 🐍"
replaced_text = clean_essay.replace("python", "Python 🐍 ")
print("4. Replaced Text:")
print(replaced_text)
print()

# 5. Split into sentences
sentences = clean_essay.split(". ")
print("5. Sentences List:")
print(sentences)
print()

# 6. Print numbered sentences
print("6. Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    # Ensure sentence ends with "."
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")