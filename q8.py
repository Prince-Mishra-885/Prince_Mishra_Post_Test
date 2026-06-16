'''Q8. File Handling — Employee System: 
• Create 'employees.txt' and write 5 employees with salary 
• Read and print the file 
• Append 2 more employees 
• Read and print updated file 
• Check if file exists using os.path.exists() 
• Delete the file'''


import os

with open("employees.txt", "w") as f:
    f.write("Prince, 50000\n")
    f.write("Shivam, 60000\n")
    f.write("Sakshi, 70000\n")
    f.write("Ravi, 80000\n")
    f.write("Siddhi, 90000\n")


with open("employees.txt", "r") as f:
    print("Initial file contents:")
    print(f.read())

with open("employees.txt", "a") as f:
    f.write("Alok, 100000\n")
    f.write("Palak, 110000\n")


with open("employees.txt", "r") as f:
    print("Updated file contents:")
    print(f.read())

if os.path.exists("employees.txt"):
    print("File exists.")
else:
    print("File does not exist.")

os.remove("employees.txt")
