import random
Name = input("Name:").strip().title()
Email = input("Email:").strip().lower()
Phone = input("Phone:")
Marks = input("Marks (out of 500):")

username = Email[:Email.find("@")]

Email_valid = "@" in Email and Email.endswith(".com")
Phone_valid = Phone.isnumeric() and len(Phone) == 10
Mark_valid = Marks.isnumeric() 
All_valid = all([Email_valid, Phone_valid, Mark_valid])
 

Marks = int(Marks)
percentage = round(Marks / 500 * 100, 2)
Student_id = "STU" + str(random.randint(1000,9999))

print(f"Name: {Name}")
print(f"Email: {Email}")
print(f"username: {username}")
print(f"Email Valid: {Email_valid}")
print(f"Phone Valid: {Phone_valid}")
print(f"Mark Valid: {Mark_valid}")
print(f"Percentage: {percentage}")
print(f"All valid: {All_valid}")
print(f"Student Id: {Student_id}")


