# Student Pass or Fail System
# Objective: This program checks if a student passes or fails based on marks.

def get_marks():
    marks = int(input("Enter Your Marks:"))
    return marks


def check_result(marks):
    if marks >= 50:
        return "Pass"
    else:
        return "Fail"


def show_result(result):
    print("Students Result:", result)


def main():
    marks = get_marks()
    result = check_result(marks)
    show_result(result)


main()
