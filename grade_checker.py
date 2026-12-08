
# Grade Checker Program

score = int(input("Enter your marks (0-100): "))

if score < 0 or score > 100:
    print("Invalid marks!")

elif score >= 90:
    print("Grade: A")

elif score >= 80:
    print("Grade: B")

elif score >= 70:
    print("Grade: C")

elif score >= 60:
    print("Grade: D")

else:
    print("Grade: F")
