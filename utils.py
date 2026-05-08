# utils.py

def calculate_bmi(weight, height):
    return weight / ((height/100)**2)

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def calculate_calories(weight, height, age, activity, goal):
    bmr = 10*weight + 6.25*height - 5*age + 5

    factors = {
        "Sedentary": 1.2,
        "Light": 1.375,
        "Moderate": 1.55,
        "Active": 1.725
    }

    calories = bmr * factors[activity]

    if goal == "Weight Loss":
        calories -= 500
    elif goal == "Muscle Gain":
        calories += 400

    return int(calories)