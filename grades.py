# Tuple storing student names and grades
students = ("Alice", "Bob", "Charlie", "David", "Eva", "Frank")
grades = (85, 92, 78, 90, 88, 95)

# Function to display all students and grades
def display_all_grades():
    print("\n" + "=" * 50)
    print("           ALL STUDENT GRADES")
    print("=" * 50)
    for i in range(len(students)):
        print(f"{i+1}. {students[i]}: {grades[i]}")
    print("=" * 50)

# Function to display grade statistics
def display_statistics():
    print("\n" + "=" * 40)
    print("          GRADE STATISTICS")
    print("=" * 40)
    print(f"Total Students: {len(students)}")
    print(f"Highest Grade: {max(grades)}")
    print(f"Lowest Grade: {min(grades)}")
    print(f"Average Grade: {sum(grades) / len(grades):.2f}")
    print(f"Grade Range: {max(grades) - min(grades)}")
    print("=" * 40)

# Function to access student grade by name
def access_grade_by_name():
    print("\nAvailable Students:")
    for i, student in enumerate(students, 1):
        print(f"{i}. {student}")
    
    name = input("\nEnter student name: ").strip()
    if name in students:
        index = students.index(name)
        print(f"\n{name}'s Grade: {grades[index]}")
        print(f"Position in class: {index + 1}")
    else:
        print(f"Student '{name}' not found!")

# Function to access student grade by index
def access_grade_by_index():
    print(f"\nTotal students: {len(students)}")
    try:
        index = int(input(f"Enter student number (1-{len(students)}): ")) - 1
        if 0 <= index < len(students):
            print(f"\nStudent: {students[index]}")
            print(f"Grade: {grades[index]}")
            print(f"Position: {index + 1}")
        else:
            print("Invalid student number!")
    except ValueError:
        print("Please enter a valid number!")

# Function to find students by grade range
def find_students_by_grade_range():
    try:
        min_grade = int(input("Enter minimum grade: "))
        max_grade = int(input("Enter maximum grade: "))
        
        print(f"\nStudents with grades between {min_grade} and {max_grade}:")
        print("-" * 45)
        found = False
        for i in range(len(students)):
            if min_grade <= grades[i] <= max_grade:
                print(f"{students[i]}: {grades[i]}")
                found = True
        if not found:
            print("No students found in this grade range.")
        print("-" * 45)
    except ValueError:
        print("Please enter valid numbers!")

# Function to count students above/below average
def count_students_relative_to_average():
    average = sum(grades) / len(grades)
    above_avg = tuple(student for i, student in enumerate(students) if grades[i] > average)
    below_avg = tuple(student for i, student in enumerate(students) if grades[i] < average)
    at_avg = tuple(student for i, student in enumerate(students) if grades[i] == average)
    
    print(f"\nAverage Grade: {average:.2f}")
    print("\nStudents above average:")
    print("-" * 25)
    for student in above_avg:
        index = students.index(student)
        print(f"{student}: {grades[index]}")
    
    print("\nStudents below average:")
    print("-" * 25)
    for student in below_avg:
        index = students.index(student)
        print(f"{student}: {grades[index]}")
    
    if at_avg:
        print("\nStudents at average:")
        print("-" * 25)
        for student in at_avg:
            index = students.index(student)
            print(f"{student}: {grades[index]}")

# Function to demonstrate tuple operations
def demonstrate_tuple_operations():
    print("\n" + "=" * 50)
    print("          TUPLE OPERATIONS DEMONSTRATION")
    print("=" * 50)
    
    # Tuple concatenation
    extra_students = ("Grace", "Henry")
    extra_grades = (87, 91)
    all_students = students + extra_students
    all_grades = grades + extra_grades
    
    print("After adding new students (concatenation):")
    for i in range(len(all_students)):
        print(f"{all_students[i]}: {all_grades[i]}")
    
    # Tuple repetition
    print(f"\nTuple repetition example:")
    repeated = students[:2] * 2
    print(f"First 2 students repeated: {repeated}")
    
    # Membership testing
    test_student = "Alice"
    print(f"\nMembership testing:")
    print(f"Is '{test_student}' in students? {test_student in students}")
    
    # Tuple slicing
    print(f"\nTuple slicing examples:")
    print(f"First 3 students: {students[:3]}")
    print(f"Last 2 grades: {grades[-2:]}")
    print(f"Middle students: {students[2:4]}")
    
    # Tuple length and counting
    print(f"\nTuple properties:")
    print(f"Number of students: {len(students)}")
    print(f"Number of grades: {len(grades)}")
    print(f"Count of grade 90: {grades.count(90)}")
    
    print("=" * 50)

# Function to get grade distribution
def show_grade_distribution():
    print("\n" + "=" * 40)
    print("        GRADE DISTRIBUTION")
    print("=" * 40)
    
    # Create grade ranges
    ranges = {
        "90-100": 0,
        "80-89": 0,
        "70-79": 0,
        "60-69": 0,
        "Below 60": 0
    }
    
    for grade in grades:
        if grade >= 90:
            ranges["90-100"] += 1
        elif grade >= 80:
            ranges["80-89"] += 1
        elif grade >= 70:
            ranges["70-79"] += 1
        elif grade >= 60:
            ranges["60-69"] += 1
        else:
            ranges["Below 60"] += 1
    
    for range_name, count in ranges.items():
        percentage = (count / len(grades)) * 100
        print(f"{range_name}: {count} students ({percentage:.1f}%)")
    
    print("=" * 40)

# Main menu program
def main():
    print("=" * 60)
    print("      STUDENT GRADES MANAGEMENT SYSTEM")
    print("              (Using Tuples)")
    print("=" * 60)
    print(f"Current dataset: {len(students)} students")
    
    while True:
        print("\n" + "=" * 50)
        print("                 MAIN MENU")
        print("=" * 50)
        print("1. View All Student Grades")
        print("2. Display Grade Statistics")
        print("3. Access Grade by Student Name")
        print("4. Access Grade by Student Number")
        print("5. Find Students by Grade Range")
        print("6. Count Students Above/Below Average")
        print("7. Show Grade Distribution")
        print("8. Demonstrate Tuple Operations")
        print("9. Exit Program")
        print("=" * 50)
        
        try:
            choice = int(input("Enter your choice (1-9): "))
            
            if choice == 1:
                display_all_grades()
            elif choice == 2:
                display_statistics()
            elif choice == 3:
                access_grade_by_name()
            elif choice == 4:
                access_grade_by_index()
            elif choice == 5:
                find_students_by_grade_range()
            elif choice == 6:
                count_students_relative_to_average()
            elif choice == 7:
                show_grade_distribution()
            elif choice == 8:
                demonstrate_tuple_operations()
            elif choice == 9:
                print("\nThank you for using Student Grades Management System!")
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Please enter a number between 1-9.")
                
        except ValueError:
            print("Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user. Exiting...")
            break

# Run the program
if __name__ == "__main__":
    main()