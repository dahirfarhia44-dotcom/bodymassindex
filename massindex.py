weight = float(input("Enter your body mass in kilograms: "))
height = float(input("Enter your height in meters: "))

bmi = weight / (height * height)
print(f"your body mass index is {bmi:.2f}")
