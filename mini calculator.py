num1=int(input("Enter the first numner:"))
operator=input("Enter the operator to perform the operation (+,-,*,/):")
num2=int(input("Enter the second number"))

if operator == '+':
    result=num1+num2
elif operator == '-':
    result=num1-num2
elif operator == '*':
    result=num1*num2
elif operator == '/':
    if num2 <=0:
        result=("Division by zero is not valid!")
    else:
        result=num1/num2
else:
    print("Invlid input")

print("Result:",result)
