##### student performance anallyzer 

#1. student details
Name = input("STUDENT NAME :").strip().title()
College_Name = input("COLLEGE NAME :").strip().title()

#2. subject marks
Python = float(input("Python :"))
SQL = float(input("SQL :"))
English = float(input("English :"))
Computer = float(input("Computer :"))
statistics = float(input("Statistics :"))

#3. stores values
marks = [Python,SQL,English,Computer,statistics]

#4. marks valedation 
if all (0 <= mark <= 100 for mark in marks):
    print("\nAll marks are valid")

    #5. calculate resultes 
    Total = sum(marks)
    Average = Total / 5
    Percentage = (Total / 500) * 100

    #6. grading calculation 
    if Percentage >= 90:
        Grade = "A+"
    elif Percentage >= 80:
        Grade = "A"
    elif Percentage >= 70:
        Grade = "B"
    elif Percentage >= 60:
        Grade = "C"
    elif Percentage >= 50:
        Grade = "D"
    else:
        Grade = "F"

    #7. pass or fail 
    if all(mark >= 35 for mark in marks):
        Result = "Pass"
    else:
        Result = "Fail"

    #8. subject-wise performance 
    Subjects = ["Python","SQL","English","Computer","statistics"]

    print("\n=============== STUDENT REPORT ===============")

    print(f"Student Name : {Name}")
    print(f"College Name : {College_Name}")

    print("\n--------------- STUDENT MARKS ---------------")
    for i in range(5):
        print(f"{Subjects[i]} : {marks[i]}")

    print("\n--------------- FINAL RESULT ----------------")

    print(f"Total : {Total}/500")
    print(f"Average : {Average:.2f}")
    print(f"Percentage : {Percentage:.2f}%")
    print(f"Grade : {Grade}")
    print(f"Result : {Result}")

    print("\n============================================")

else:
    print("\nInvalid marks! Marks must be between 0 and 100.")
    print("Please run the program again with valid marks.")




