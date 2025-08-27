def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def main():
    print("Student Grade Calculator")
    try:
        subjects = int(input("Enter number of subjects: "))
        total_marks = 0

        for i in range(subjects):
            marks = float(input(f"Enter marks for subject {i+1}: "))
            total_marks += marks

        percentage = total_marks / subjects
        grade = calculate_grade(percentage)

        print("\n===== Results =====")
        print(f"Total Marks: {total_marks}")
        print(f"Percentage: {percentage:.2f}%")
        print(f"Grade: {grade}")
    
    except ValueError:
        print(" Invalid input! Please enter numbers only.")

if __name__ == "__main__":
    main()

