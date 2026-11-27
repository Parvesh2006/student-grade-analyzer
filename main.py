def calculate_grade(avg):
    if avg >= 91:
        return "O"
    elif avg >= 81:
        return "A+"
    elif avg >= 71:
        return "B"
    elif avg >= 61:
        return "B+"
    elif avg >= 50:
        return "C"
    else:
        return "D"
name = input("Enter student name: ")
m = int(input("Enter number of subjects: "))
if m <= 0:
    print("Invalid subject count")

else:
    marks = []
    for i in range(m):
        mark = int(input("Enter marks: "))
        marks.append(mark)
    valid = True
    for mark in marks:
        if mark < 0 or mark > 100:
            valid = False
    if valid:
        total = sum(marks)
        avg = total / m
        grade = calculate_grade(avg)
        if avg >= 50:
            result = "Pass"
        else:
            result = "Fail"
        student = {
            "Name": name,
            "Marks": marks,
            "Total": total,
            "Average": avg,
            "Grade": grade,
            "Result": result
        }
        print("\n--- Student Performance Report ---")
        print("Name:", student["Name"])
        print("Marks:", student["Marks"])
        print("Total:", student["Total"])
        print("Average:", student["Average"])
        print("Grade:", student["Grade"])
        print("Result:", student["Result"])

    else:
        print("Invalid marks. Enter marks between 0 and 100.")