def get_student_name():
    while True:
        verified = 0
        student_name = str(input("Enter student name: "))

        for character in student_name:
            if character in "0123456789":
                print("Invalid Input. Try again.")
                break

            else:
                verified += 1

        if verified == 10:
            return  student_name

def get_student_course():
    while True:
        verified = 0
        student_course = str(input("Enter student course: "))

        for character in student_course:
            if character in "0123456789":
                print("Invalid Input. Try again.")
                break

            else:
                verified += 1

        if verified == 10:
            return student_course
            
def get_attendance():
    while True:
        try:
            no_classes_held = int(input("Enter the number of classes held: "))
            no_classes_attended = int(input("Enter the number of classes attended: "))
            break

        except ValueError:
            print("Invalid input. Try again.")

    return no_classes_held, no_classes_attended


def calculation_and_display():
    name = get_student_name()
    course = get_student_course()
    classes_held, classes_attended = get_attendance()

    if ((classes_attended/classes_attended) * 100) >= 75:
        print(f"{name}, {course}: Allowed for the exam.")

    else:
        print(f"{name}, {course}: Not allowed for the exam.")


def main():
    calculation_and_display()

main()
