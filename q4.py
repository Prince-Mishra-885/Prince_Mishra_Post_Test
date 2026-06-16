'''Q4. Create a Student Registration System:
• Create your own exception: InvalidAgeError 
• Create your own exception: InvalidMarksError 
• Ask user to enter: name, age, marks 
• If age < 15 or age > 30 → raise InvalidAgeError 
• If marks < 0 or marks > 100 → raise InvalidMarksError 
• If valid → print 'Student registered successfully!'
• Handle both exceptions and add finally block'''

class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

try:
    name = input("Enter student's name: ")
    age = int(input("Enter student's age: "))
    marks = int(input("Enter student's marks: "))

    if age < 15 or age > 30:
        raise InvalidAgeError("Invalid age, Age must be between 15 and 30.")
    
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Invalid marks, Marks must be between 0 and 100.")
    
    print("Student registered successfully!") 

except InvalidAgeError as e:
    print(e)

except InvalidMarksError as e:
    print(e)

finally:
    print("Registration process completed.")
    