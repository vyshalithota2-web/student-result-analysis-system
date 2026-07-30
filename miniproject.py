#student result analysis system
name = str(input("enter student name: "))
maths = int(input("enter maths marks: "))
science = int(input("enter science marks: "))
social = int(input("enter social marks: "))
AI = int(input("enter AI marks: "))
physics = int(input("enter physics marks: "))
total = maths + science + social + AI + physics
percentage = total/5
if (maths<35 or science<35 or social<35 or AI<35 or physics<35):
    result = "fail"
    grade = "F" 
else:
    result = "pass"
if (percentage >= 90):
    grade = "A"
elif (percentage >= 80):
    grade = "B"
elif (percentage >= 70):
    grade = "C"
elif (percentage >= 60):
    grade = "D"
else:
    grade = "E"
print("\n student name", name)
print("total marks", total)
print("student percentage", percentage)
print("student grade", grade)
print("student reslut", result)
