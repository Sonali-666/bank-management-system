#Mini calculator that perform addition,subtraction,multilication and division
num1=int(input("Enter the first number:"))
operation=input("Enter the operation to perform(+,-,*,/):")
num2=int(input("Enter the second number:"))
if operation=="+":
    print(num1+num2)
elif operation=="-":
    print(num1-num2)
elif operation=="*":
    print(num1*num2)
elif operation=="/":
    print(num1/num2)
else:
    print("Invalid Input")
