a = input("Student Name:")

english = int(input("Enter english marks:" ))
hindi = int(input("Enter hindi marks:"))
marathi = int(input("Enter marathi marks:"))
math = int(input("Enter math marks:"))
science = int(input("Enter science marks:"))

obtained_marks = english+hindi+marathi+math+science

total_marks = 500

percentage = (obtained_marks/total_marks)*100

print("Student Name :",a)
print("Obtained Marks :",obtained_marks)
print("Percentage :",percentage)

if(percentage>=75):
    print("Grade A+")
elif(percentage>=45):
    print("Grade B+")
else:
    print("Grade C+")

if (percentage >=45):
    print("PASS")
else:
    print("FAIL")
