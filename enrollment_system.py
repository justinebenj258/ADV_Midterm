# Update version
name = input("Full Name: ")
address = input("Address: ")
age = int(input("Age: "))

print("Courses:")
print("1. BSCS:")
print("2. BSIT:")
course_choice = input("Select course (1 or 2):")

if course_choice =="1":
   course = "BSIT"
elif course_choice == "2":
   course =  "BSCS"
else:
   course = "Invalid Course"

subjects = int(input("Number of subjects: "))
rate = 5500
total = int(subjects) * rate

print("\n--- ENROLLMENT SUMMARY ---")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", course)
print("Subjects:", subjects)
print("Total Payment:", total)
