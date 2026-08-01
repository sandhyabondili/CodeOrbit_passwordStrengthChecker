password = input("Enter your password: ")

length = len(password) >= 8
upper = any(c.isupper() for c in password)
lower = any(c.islower() for c in password)
digit = any(c.isdigit() for c in password)
special = any(not c.isalnum() for c in password)

if length and upper and lower and digit and special:
    print("Strong Password")
else:
    print("Weak Password")
    print("Your password should contain:")
    if not length:
        print("- At least 8 characters")
    if not upper:
        print("- One uppercase letter")
    if not lower:
        print("- One lowercase letter")
    if not digit:
        print("- One number")
    if not special:
        print("- One special character")