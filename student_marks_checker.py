print("Welcome Please Enter Your Name")
student_name = input()
print(f"Hello {student_name}")
subjects = ("English", "Urdu", "Math")
english = int(input("Enter English marks: "))
urdu = int(input("Enter Urdu marks: "))
math = int(input("Enter Math marks: "))
marks = (english,urdu,math)
total_marks = sum(marks)
print(total_marks)
for index, mark in enumerate(marks): 
    if mark < 40:
        print(f"You are Fail in {subjects[index]}")
    else:
        print(f"You are pass in {subjects[index]}")
if  marks[0] < 40 or marks[1] < 40 or marks[2] < 40 : 
        print(f"Overall you are Fail \n Sorry!")
else:
    print(f"Overall you are Pass \n Congrats!")