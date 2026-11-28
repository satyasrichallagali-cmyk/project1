
# University Scholarship Allocation

students = []
eligible_students = []

n = int(input("Enter number of students: "))

for i in range(n):
    print("\nEnter details of Student", i + 1)

    name = input("Enter student name: ")
    marks1 = float(input("Enter Subject 1 marks: "))
    marks2 = float(input("Enter Subject 2 marks: "))
    marks3 = float(input("Enter Subject 3 marks: "))
    attendance = float(input("Enter attendance percentage: "))
    income = float(input("Enter family annual income: "))

    total = marks1 + marks2 + marks3
    aggregate = total / 3

    # Scholarship eligibility conditions
    if (aggregate >= 75 and
        marks1 >= 60 and
        marks2 >= 60 and
        marks3 >= 60 and
        attendance >= 75 and
        income <= 250000):

        students.append([name, aggregate, attendance, income])

        print("Eligible for scholarship")

    else:
        print("Not eligible for scholarship")

# Ranking eligible students
for i in range(len(students)):
    for j in range(i + 1, len(students)):

        if (students[j][1] > students[i][1] or
            (students[j][1] == students[i][1] and
             students[j][2] > students[i][2]) or
            (students[j][1] == students[i][1] and
             students[j][2] == students[i][2] and
             students[j][3] < students[i][3])):

            temp = students[i]
            students[i] = students[j]
            students[j] = temp

print("\n===== SCHOLARSHIP RANK LIST =====")

for i in range(len(students)):
    print("\nRank:", i + 1)
    print("Name:", students[i][0])
    print("Aggregate:", students[i][1])
    print("Attendance:", students[i][2])
    print("Family Income:", students[i][3])

if len(students) == 0:
    print("No eligible students found.")
