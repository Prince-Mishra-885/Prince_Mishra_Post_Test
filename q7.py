'''Q7. Set & Dictionary Operations:
• Create a set of 6 students (with 2 duplicates) 
• Print set — duplicates automatically removed 
• Add 2 new students to set 
• Create a dictionary of 4 students with their marks 
• Loop through dictionary: → marks >= 75: print 'Distinction' : 
→ marks >= 60: print 'Pass' 
→ marks < 60 : print 'Fail' '''


#Set

students_set = {"Alice", "Bob", "Charlie", "David", "Alice", "Eve"}  # 2 duplicates
print("Students set (duplicates removed):", students_set)

students_set.add("Frank")
students_set.add("Grace")
print("Students set after adding new students:", students_set)



#Dictionary
students_dict = {
    "Alice": 85,
    "Bob": 70,
    "Charlie": 55,
    "David": 90
}

for student, marks in students_dict.items():
    if marks >= 75:
        print(f"{student}: Distinction")
    elif marks >= 60:
        print(f"{student}: Pass")
    else:
        print(f"{student}: Fail")



