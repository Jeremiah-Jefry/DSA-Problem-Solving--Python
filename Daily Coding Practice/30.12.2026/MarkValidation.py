try:
    marks = float(input("Enter the Student Marks:"))

    if marks<0 or marks>100:
        raise ValueError("Marks Must be between 0 and 100.")
except ValueError as err:
    print(f"Error : {err}")

else:
    print(f"Valid Marks Entered : {marks}")

