def validate_password(password):
    # Check password length
    if len(password) < 8:
        return False

    # Initialize conditions
    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    # Special characters
    symbols = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~"

    # Check every character
    for character in password:
        if character.islower():
            has_lower = True
        elif character.isupper():
            has_upper = True
        elif character.isdigit():
            has_digit = True
        elif character in symbols:
            has_symbol = True

    # Validate all conditions
    return has_lower and has_upper and has_digit and has_symbol


# Main program
print("PASSWORD VALIDATION")
print("-------------------")

password = input("Enter your password: ")
result = validate_password(password)

if result:
    print("Valid Password")
else:
    print("Invalid Password")
