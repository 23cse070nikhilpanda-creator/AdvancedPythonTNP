def check_password(password):

    special_chars = "!@#$%^&*()_+-=[]{}|;:'\",.<>?/"

    if password.isdigit():
        return False, " Password cannot contain only numbers"

    if len(password) < 8:
        return False, " Password must be at least 8 characters long"
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True
        elif ch in special_chars:
            has_special = True

    if not has_upper:
        return False, " Add at least one uppercase letter"
    if not has_lower:
        return False, " Add at least one lowercase letter"
    if not has_digit:
        return False, " Add at least one number"
    if not has_special:
        return False, " Add at least one special character"

    return True, " Password is STRONG"



print(" Create a Strong Password")
print("Rules:")
print("- Minimum 8 characters")
print("- Uppercase + Lowercase")
print("- Number + Special character\n")

while True:
    password = input("Enter password: ")

    status, message = check_password(password)
    print(message)

    if status:
        print(" Password accepted successfully!")
        break
    else:
        print("Please try again...\n")
        