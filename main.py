

import pandas as pd
import numpy as np

# Load CSV file
df = pd.read_csv("attendance.csv")

# Extract names
names = df.iloc[:, 0]

# Extract attendance data (only numbers)
attendance = df.iloc[:, 1:]

# Convert to numpy array
attendance = attendance.values

# Total days
total_days = attendance.shape[1]

print("===== Attendance Report =====\n")

for i in range(len(names)):
    present_days = np.sum(attendance[i])
    percentage = (present_days / total_days) * 100

    print(f"Name: {names[i]}")
    print(f"Present Days: {present_days}/{total_days}")
    print(f"Attendance: {percentage:.2f}%")

    if percentage < 75:
        print("Status: Short Attendance ⚠️")
    else:
        print("Status: OK ✅")

    print()