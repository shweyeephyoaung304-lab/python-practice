

user_password = input("Please enter your password: ")

password_length = len(user_password)
def check_password(password_length):

    if 6 <= password_length <= 10:
        return "Medium"
    elif password_length >= 10:
        return "Strong"
    else:
        return "Weak"

print("your password is", check_password(password_length))
