
import string
import getpass  

def check_password_strength():
    password = getpass.getpass("Enter your password: ")
    strength = 0
    strength_info = ""
    lower_char_count = 0
    upper_char_count = 0
    digit_count = 0
    special_char_count = 0

    
    for char in password:
        if char in string.ascii_lowercase:
            lower_char_count += 1
        elif char in string.ascii_uppercase:
            upper_char_count += 1
        elif char in string.digits:
            digit_count += 1
        else:
            special_char_count += 1
    
    if lower_char_count >= 1:
        strength += 1
    if upper_char_count >= 1:
        strength += 1
    if digit_count >= 1:
        strength += 1
    if special_char_count >= 1:
        strength += 1

    if strength == 1:
        strength_info = "Very Weak, Change Now"
    elif strength == 2:
        strength_info = "Not a Good Password, Change Now"
    elif strength == 3:
        strength_info = "Medium, Could be Stronger"
    elif strength == 4:
        strength_info = "Strong Password, Good Job"

    print("\nYour password has: ")    
    print(f"Lowercase Characters: {lower_char_count}")
    print(f"Uppercase Characters: {upper_char_count}")
    print(f"Digits: {digit_count}")
    print(f"Special Characters: {special_char_count}")
    print(f"Password Strength: {strength}/4")
    print(f"Hint: {strength_info}\n")


def ask_for_password(another_pwd=False):
    while True: 
        if another_pwd:
            choice = input("Do you want to enter another password? (y/n): ")
        else:
            choice = input("Do you want to check the strength of a password? (y/n): ")

        if choice.lower() == 'y':
            return True
        elif choice.lower() == 'n':
            return False 
        else:
            print("Invalid input. Please enter 'y' or 'n'.")
    


if __name__ == "__main__":
    print("+++ Welcome to the Password Strength Checker! +++")
    
    ask_for_pwd = ask_for_password()
    
    while ask_for_pwd:
        check_password_strength()
        ask_for_pwd = ask_for_password(another_pwd=True)
        
    print("Goodbye!")