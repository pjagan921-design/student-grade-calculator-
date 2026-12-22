def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=== Student Grade Calculator ===")
    name = input("Enter student name: ").strip()

    subjects = ["Subject 1", "Subject 2", "Subject 3", "Subject 4", "Subject 5"]
    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Please enter a mark between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    total = sum(marks)
    average = total / len(marks)
    grade = calculate_grade(average)
    result = "Pass" if all(mark >= 35 for mark in marks) else "Needs improvement"

    print("\n=== Student Report ===")
    print(f"Name: {name}")
    print(f"Total: {total:.1f}/500")
    print(f"Average: {average:.1f}%")
    print(f"Grade: {grade}")
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
