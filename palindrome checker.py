#Palindrome Checker
text=input("enter the word:")
if text==text[::-1]:
    print("it is a palindrome")
else:
    print("it is not a palindrome")
