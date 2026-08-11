from models.student import Student
def main():
    print("STUDENT MARKS CALCULATOR")

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    student = Student(name, roll_no)

    student.enter_marks()
    student.display_result()


if __name__ == "__main__":
    main()