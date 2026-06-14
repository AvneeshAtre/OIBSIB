print("===== BMI Calculator =====")

# Taking input from user
weight = float(input("Enter your weight (in kg): "))
height = float(input("Enter your height (in meters): "))


bmi = weight / (height ** 2)


print(f"\nYour BMI is: {bmi:.2f}")


if bmi < 18.5:
    category = "Underweight"
elif bmi < 25:
    category = "Normal Weight"
elif bmi < 30:
    category = "Overweight"
else:
    category = "Obese"

print("Category:", category)
