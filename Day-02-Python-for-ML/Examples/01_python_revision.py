
# Day 2 - Python Revision

# List
marks = [80, 85, 90, 75, 95]

print("Marks:", marks)
print("Total:", sum(marks))

# Dictionary
student = {
    "name": "Arun",
    "age": 21,
    "course": "Python",
    "percentage": 85
}

print("\nStudent Details")

for key, value in student.items():
    print(key, ":", value)

# Function
def calculate_average(values):
    return sum(values) / len(values)

average = calculate_average(marks)

print("\nAverage:", average)

# Condition
if average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")
