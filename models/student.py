from models.student_base import StudentBase


class Student(StudentBase):

    def __init__(self, name, roll_no):
        self.__name = name
        self.__roll_no = roll_no

        self.marks = []

        self.subjects = (
            "Python",
            "Maths",
            "Science",
            "English",
            "Computer"
        )

        self.grades = set()
        self.subject_marks = {}

    def get_name(self):
        return self.__name

    def get_roll_no(self):
        return self.__roll_no

    def enter_marks(self):
        for subject in self.subjects:
            while True:
                try:
                    mark = int(input(f"Enter marks for {subject}: "))

                    if 0 <= mark <= 100:
                        self.marks.append(mark)
                        self.subject_marks[subject] = mark
                        break

                    print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Enter a valid number.")

    def calculate_total(self):
        return sum(self.marks)

    def calculate_percentage(self):
        return (self.calculate_total() / 500) * 100

    def calculate_grade(self):
        percentage = self.calculate_percentage()

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 50:
            grade = "D"
        else:
            grade = "F"

        self.grades.add(grade)
        return grade

    def display_result(self):
        print("\n========== STUDENT RESULT ==========")

        print("Name       :", self.get_name())
        print("Roll Number:", self.get_roll_no())

        print("\nSubject Marks:")

        for subject, mark in self.subject_marks.items():
            print(f"{subject:<12}: {mark}")

        print("\nTotal      :", self.calculate_total(), "/ 500")
        print("Percentage :", self.calculate_percentage(), "%")
        print("Grade      :", self.calculate_grade())

        print("====================================")