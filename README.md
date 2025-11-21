Project Report: Student Marksheet Generator


1. Introduction
   
In the educational sector, managing student grades manually is time-consuming and prone to calculation errors. Teachers often spend hours verifying totals and converting averages into letter grades. This project, Student Marksheet Generator, is a Python-based tool designed to automate this process, ensuring accuracy and efficiency.


2. Problem Definition
   
The core problem addressed by this project is the manual overhead involved in academic record-keeping. Specifically, the challenges are:

Calculation Errors: Manual addition and division can lead to mistakes.

Time Consumption: Calculating grades for a large class is slow.

Data Loss: Paper-based records can be easily lost or damaged.


3. Proposed Solution
   
The solution is a Command Line Interface (CLI) application developed in Python. It performs the following functions:

Data Collection: Accepts student details (Name, Registration Number) and marks for specific subjects.

Automated Processing: Instantly calculates the Total Marks and the Cumulative Grade Point Average (CGPA).

Logic-Based Grading: Automatically assigns a letter grade (S, A, B, C, D, F) based on the calculated CGPA using conditional logic.

Digital Record Keeping: Appends the results to a text file (results.txt) for permanent storage.


4. Code Description & Logic

The code is structured into a single module with a top-down design flow. Below is the breakdown of the logic used:


A. Input Section

Variables: name and reg_no store the student's identity.

List Data Structure: A list named subjects holds the course names (Programming, Maths, Physics, English).

Looping: A for loop iterates through the subjects list to prompt the user for marks one by one. This reduces code repetition.


B. Calculation Engine

Summation: The sum() function is used to calculate the total of all marks entered.

CGPA Logic: The program calculates the average score and divides it by 10 to derive the CGPA (on a scale of 10).

Formula: CGPA = (Total Marks / Number of Subjects) / 10


C. Decision Making (Conditional Logic)

A strict if-elif-else ladder is used to determine the Final Grade based on the CGPA:

S Grade: CGPA ≥ 9.0

A Grade: 8.0 ≤ CGPA < 9.0

B Grade: 7.0 ≤ CGPA < 8.0

C Grade: 6.0 ≤ CGPA < 7.0

D Grade: 5.0 ≤ CGPA < 6.0

F Grade: CGPA < 5.0 (Fail)


D. File Handling

The program uses Python's built-in open() function with the append mode ('a').

It writes the current timestamp (using the datetime library), student details, and the calculated results to results.txt.

The with statement ensures the file is properly closed after writing, preventing data corruption.



5. Conclusion

The Student Marksheet Generator successfully solves the problem of manual grading. It is accurate, fast, and provides a permanent digital record of student performance. This project demonstrates the practical application of Python concepts such as lists, loops, conditionals, and file I/O operations.
