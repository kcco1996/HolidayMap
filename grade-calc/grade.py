def parse_marks(raw: str ):

    #Split on commas filter on empties
    
    parts = [p.strip() for chunk in raw.split(',') for p in chunk.split()]
    marks = []
    errors = []
    for p in parts:
        try:
            val = float(p)
            if 0 <= val <= 100:
                marks.append(val)
            else:
                errors.append(f"Out of range (0–100): {p}")
        except ValueError:
            errors.append(f"Not a number: {p}")
    return marks, errors 

# Grades variables

def letter_grade(avg: float):
    if avg >= 70: return "A"
    if avg >= 60: return "B"
    if avg >= 50: return "C"
    if avg >= 40: return "D"
    return "F"

def main():
    print("Grade calculator")
    raw = input ("Enter marks separated by commas or spaces")
    marks, errors = parse_marks(raw)

    if errors:
        print("\n Some inputs were ignored")
        for e in errors:
            print(" -", e)

    if not marks:
        print(" n\ No valid marks provided, Exiting!")
        return
    

    count = len(marks)
    total = sum(marks)
    avg = total / count
    hi = max(marks)
    lo = min(marks)
    grade = letter_grade(avg)

    print("\n Results")
    print(f"Count:   {count}")
    print(f"Average: {avg:.2f}")
    print(f"Highest: {hi:.2f}")
    print(f"Lowest:  {lo:.2f}")
    print(f"Grade:   {grade}")


if __name__ == "__main__":
    main()




