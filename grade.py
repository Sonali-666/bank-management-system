#Write a python program to input marks of 5 subjects , calculate total , percentage and grade
marks=[]
for i in range(5):
    m=int(input(f"Enter the marks of subject {i+1} :"))
    marks.append(m)
total=sum(marks)
percentage=total/5

if percentage>=90:
    grade="A+"
elif percentage>=80:
    grade="A"
elif percentage>=70:
    grade="B"
elif percentage>=60:
    grade="C"
elif percentage>=50:
    grade="D"
elif percentage>=35:
    grade="E"
else:
    grade="Fail"
print("-----Result-----")
print(f"Total Marks:{total}")
print(f"Percentage:{percentage}")
print(f"Grade:{grade}")
