#write a python program that checls whether a password is strong or wweak based on the follwing rules: At least 8 characters, contains uppercase and lowercase letters, contains  a number, contains a specia symbol
password=input("Enter your Password:")

has_upper=any(ch.isupper() for ch in password)
has_lower=any(ch.islower() for ch in password)
has_digit=any(ch.isdigit() for ch in password)
has_special=any(ch in "!@#$%^&*()_+={}[]:;<>,.?/" for ch in password)
long_enough=len(password)>=8

if all([has_upper,has_lower,has_digit,has_special,long_enough]):
    print("Strong Password")
else:
    print("Weak password")
