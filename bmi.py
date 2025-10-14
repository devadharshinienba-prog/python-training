print ("Body Mass Index")
name = str(input("enter the name :"))
age = int(input("enter the age : "))
height = float(input ("enter the height in cm : "))
weight = float(input("enter the weight in kg : "))
height  = height / 100
bmi = weight / (height ** 2)
print(f"Your BMI is: {bmi:.2f}")
if bmi < 18.5:
    print("Category: Underweight")
elif 18.5 <= bmi < 24.9:
    print("Category: Normal weight")
elif 25 <= bmi < 29.9:
    print("Category: Overweight")
else:
    print("Category: Obesity")
