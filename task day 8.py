score = int(input("Enter student's score: "))

if score > 95:
    print("Grade: A+")
    print(" Congratulations! High Distinction ")
elif score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F (Fail)")