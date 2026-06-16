'''Q5. Create a File Reader System: 
• Ask user to enter a filename 
• Try to open and read the file 
• If file not found → print 'File does not exist!' 
• If file is empty → print 'File is empty!' 
• If success → print total number of lines in file 
• Add finally block → print 'Operation complete!'''

filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()
        if not lines:
            print("File is empty!")
        else:
            print(f"Total number of lines in file: {len(lines)}")
except FileNotFoundError:
    print("File does not exist!")
finally:
    print("Operation complete!")