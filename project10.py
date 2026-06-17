
import numpy as np

# Student names
students = np.array(["kartik", "Rohit", "Rahul", "Jaya", "Ankit"])

# Marks (out of 100)
marks = np.array([85, 40, 78, 92, 55])

print("===== Student Marks Report =====\n")

# Average marks
avg = np.mean(marks)
print("Average Marks:", avg)

# Highest marks
highest = np.max(marks)
topper = students[np.argmax(marks)]
print("Highest Marks:", highest)
print("Topper:", topper)

# Lowest marks
lowest = np.min(marks)
low_student = students[np.argmin(marks)]
print("Lowest Marks:", lowest)
print("Lowest Student:", low_student)

print("\n----- Individual Result -----")

# Pass/Fail (pass if >= 50)
for i in range(len(students)):
    print(f"\nName: {students[i]}")
    print(f"Marks: {marks[i]}")
    
    if marks[i] >= 50:
        print("Result: Pass ✅")
    else:
        print("Result: Fail ❌")