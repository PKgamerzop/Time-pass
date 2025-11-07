weight = float(input("Enter the Weight: "))
height = float(input("Enter the Hieght: "))

bmi = weight / height**2

if bmi < 18.5:
    category = "Underweight"
elif bmi < 24.9:
    category = "Normal weight"
elif bmi < 29.9:
    category = "Over weight"
else :
    category = "Obesity"

print(f"BMI value: {bmi:.2f}")
print("Category: ", category)

