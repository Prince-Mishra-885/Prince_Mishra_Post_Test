'''Q9. JSON — Student Database:
• Create a list of 4 students: Each student: name, age, city, course, marks
• Save to 'students.json' with indent=4 
• Read the file back 
• Print only students with marks > 70 
• Print total number of students '''


import json

students = [
    {"name": "Alice", "age": 20, "city": "New York", "course": "Math", "marks": 85},
    {"name": "Bob", "age": 22, "city": "Los Angeles", "course": "Science", "marks": 65},
    {"name": "Charlie", "age": 19, "city": "Chicago", "course": "History", "marks": 75},
    {"name": "David", "age": 21, "city": "Houston", "course": "Art", "marks": 55}
]

with open("students.json", "w") as f:
    json.dump(students, f, indent=4)

with open("students.json", "r") as f:
    students = json.load(f)

print("Students with marks > 70:")
for student in students:
    if student["marks"] > 70:
        print(f"Name: {student['name']}, Age: {student['age']}, City: {student['city']}, Course: {student['course']}, Marks: {student['marks']}")

print(f"Total number of students: {len(students)}")