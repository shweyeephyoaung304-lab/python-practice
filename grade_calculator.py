# Exercise: Grade Calculator

score = int(input("What is your score? "))
def calculate_grade(score):
    if score >= 90:
        return "A"
    elif 89 >= score >= 80:
        return "B"
    elif 79 >= score >= 70:
        return "C"
    elif 69 >= score >= 60:
        return "D"
    else:
        return "F"

print("The result is", calculate_grade(score))

calculate_grade(score)