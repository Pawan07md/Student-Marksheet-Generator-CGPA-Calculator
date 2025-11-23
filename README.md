# Student Marksheet Generator

## Project Description
This is a Python-based console application designed to automate the process of generating student result reports. It takes student details and marks as input, calculates the CGPA based on a 10-point scale, assigns a grade letter, and saves the record to a log file.

## Features
* **Input Handling:** Accepts Name, Registration Number, and marks for 4 subjects.
* **Calculation Logic:** Automatically computes Total Marks and converts percentage to CGPA.
* **Grading System:** Assigns grades (S, A, B, C, D, F) based on CGPA thresholds.
* **Data Persistence:** Appends every generated result to a `results.txt` file with a timestamp.

## Prerequisites
* Python 3.x installed on the system.

## How to Run the Code
1.  Ensure Python is installed.
2.  Save the script as `main.py`.
3.  Open your terminal or command prompt.
4.  Navigate to the directory containing the file.
5.  Run the command:
    ```bash
    python main.py
    ```

## Code Structure
* `datetime`: Imported to timestamp the records in the log file.
* `subjects`: A list containing the subject names.
* `marks`: A list used to store user inputs.
* `results.txt`: The external file where data is persistently stored.
