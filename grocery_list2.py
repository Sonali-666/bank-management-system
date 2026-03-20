#Grocery List using simle python concept
product=input("Enter your product name:")
quantity=int(input("Enter the quantity of te product:"))
price=int(input("Enter the price of the product:"))
def calc():
    total_amt=float(quantity*price)
    print("Total amount of the product is:",total_amt)
calc()
