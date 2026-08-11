def get_mark(subject):
    while True:
        try:
            mark = int(input(f"Enter marks for {subject}: "))

            if 0 <= mark <= 100:
                return mark

            print("Marks must be between 0 and 100.")

        except ValueError:
            print("Enter a valid number.")