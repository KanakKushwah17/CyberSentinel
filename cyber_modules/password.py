def password_security():
    
    print("\n=========================================")
    print("        PASSWORD SECURITY")
    print("===========================================")

    password = input("Enter Password: ")

    score = 0

    # Length Check
    if len(password) >= 8:
        score += 1

    upper = False
    lower = False
    number = False
    special = False

    special_chars = "!@#$%^&*()_+-=<>?/"

    for ch in password:

        if ch.isupper():
            upper = True

        elif ch.islower():
            lower = True

        elif ch.isdigit():
            number = True

        elif ch in special_chars:
            special = True

    if upper:
        score += 1

    if lower:
        score += 1

    if number:
        score += 1

    if special:
        score += 1

    print("\nPassword Analysis")
    print("-" * 30)

    if score == 5:
        print("Strength : Strong ")

    elif score >= 3:
        print("Strength : Medium ")

    else:
        print("Strength : Weak ")

    print("\nSuggestions:")

    if len(password) < 8:
        print("- Use at least 8 characters")

    if upper == False:
        print("- Add uppercase letters")

    if lower == False:
        print("- Add lowercase letters")

    if number == False:
        print("- Add numbers")

    if special == False:
        print("- Add special characters")

