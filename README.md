# University Scholarship Allocation System

## 1. Problem Statement
The University Scholarship Allocation System is designed to evaluate student applications based on aggregate marks, subject-wise minimum scores, attendance percentage, and family income criteria. The system identifies eligible students, ranks them according to their academic performance, and resolves ties using predefined rules.

## 2. Objectives
- Evaluate students based on aggregate marks.
- Check minimum subject-wise marks requirements.
- Verify attendance eligibility.
- Check family income criteria.
- Identify eligible and ineligible applicants.
- Rank eligible students based on their performance.
- Resolve ties using predefined ranking rules.

## 3. Input Requirements
The system accepts the following details for each student:

- Student Name
- Aggregate Marks
- Subject-wise Marks
- Attendance Percentage
- Annual Family Income

## 4. Eligibility Criteria
A student is considered eligible for the scholarship only if they satisfy all the specified conditions:

- Minimum aggregate marks requirement.
- Minimum marks in each subject.
- Required attendance percentage.
- Annual family income within the specified limit.

## 5. Ranking Criteria
Eligible students are ranked based on the following rules:

1. Higher aggregate marks receive higher priority.
2. If aggregate marks are equal, higher attendance receives priority.
3. If attendance is also equal, the predefined tie-breaking rules are applied.

## 6. Technologies Used
- Programming Language: Python
- Concepts Used:
  - Variables and Data Types
  - Conditional Statements
  - Loops
  - Lists
  - Functions
  - Sorting
  - Comparison Operations

## 7. Algorithm
1. Start the program.
2. Accept the number of student applicants.
3. Read each student's academic and personal details.
4. Check the eligibility conditions.
5. Separate eligible and ineligible students.
6. Rank eligible students based on aggregate marks.
7. Apply tie-breaking rules when required.
8. Display the eligible students with their ranks.
9. Display the ineligible applicants.
10. Stop the program.

## 8. Expected Output
The program displays:
- List of eligible students.
- List of ineligible students.
- Scholarship ranking of eligible students.
- Tie-breaking results.
- Final scholarship allocation details.

## 9. Conclusion
This project demonstrates how Python can be used to automate university scholarship allocation. It ensures systematic evaluation, accurate eligibility checking, fair ranking, and transparent tie resolution.
