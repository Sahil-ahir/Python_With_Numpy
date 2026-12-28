# <p>Create the class register data for a fictional coaching class in 
# 'coaching_arrays.ipynb': call `np.random.seed(42)`, then build `roll_no`
#  with `np.arange(101, 141)`, `marks` as a 40 x 5 array with 
# `np.random.randint(35, 101, size=(40, 5))`, `attendance_pct` 
# with `np.random.randint(60, 101, size=40)`, and `batch` with 
# `np.random.choice(['Morning', 'Evening', 'Weekend'], size=40,
#  p=[0.5, 0.3, 0.2])`. Print the shape of each array.</p>

import numpy as np

np.random.seed(42)

roll_no = np.arange(101,141)

marks = np.random.randint(35, 101, size=(40,5))

attendance_pct = np.random.randint(60, 101, size=40)

batch = np.random.choice(
    ['Morning','Evening','Weekend'],
    size = 40,
    p=[0.5,0.3,0.2] 
)

print("Roll Number :", roll_no)
print("Marks: ", marks)
print("Attendance: ", attendance_pct)
print("Batch: ", batch)