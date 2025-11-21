import datetime

def main():
    print("-------- MARKSHEET GENERATOR --------")
    name = input("Student Name: ")
    Reg = input("Reg Number: ")

    subjects = ["programming","Maths", "Physics", "English"]
    marks = []
    print("Enter Marks (out of 100):")
    
    for sub in subjects:
        m = float(input(f"  {sub}: "))
        marks.append(m)

    total = sum(marks)
    avg = (total / len(subjects))/10

    if avg >= 9: grade = "S"
    elif avg >= 8: grade = "A"
    elif avg >= 7: grade = "B"
    elif avg >= 6: grade = "C"
    elif avg >= 5: grade = "D"
    else: grade = "F"

    print("\n----- RESULTS -----")
    print("==========================================")
    print(f"           VIT UNIVERSITY REPORT          ")
    print("==========================================")
    print(f"  Name:        {name}")
    print(f"  Reg no:      {Reg}")
    print(f"  Total:       {total}")
    print(f"  CGPA:        {avg:.2f}")
    print(f"  Final Grade: {grade}")

    with open("results.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | {name} | {avg:.2f} | {grade}\n")
    print("\n[Data Saved to results.txt]")

if __name__ == "__main__":
    main()