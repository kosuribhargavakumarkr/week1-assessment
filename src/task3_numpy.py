
import numpy as np

# Create marks array for 4 students and 3 subjects

marks = np.array([
    [80, 75, 90],
    [70, 85, 80],
    [90, 95, 85],
    [60, 70, 75]
])

print("Student Marks:")
print(marks)


# 1. Print array shape

print("\nArray Shape:", marks.shape)


# 2. Calculate student averages (axis=1)

student_averages = np.mean(marks, axis=1)

print("\nStudent Averages:")
print(student_averages)


# 3. Calculate subject averages (axis=0)

subject_averages = np.mean(marks, axis=0)

print("\nSubject Averages:")
print(subject_averages)


# 4. Add 5 grace marks using broadcasting

grace_marks = marks + 5

print("\nMarks After Adding 5 Grace Marks:")
print(grace_marks)


# 5. Calculate weighted scores using np.dot

weights = np.array([0.4, 0.3, 0.3])

weighted_scores = np.dot(grace_marks, weights)

print("\nWeighted Scores:")
print(weighted_scores)
