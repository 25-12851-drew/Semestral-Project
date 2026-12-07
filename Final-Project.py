# BMI CALCULATOR
# Group Members: Demafelix John Andrew, Tero John Cen, Flordelyne Panganiban, Olarte James Robin, Adiz Marc Julius

def get_bmi(weight, height):
    return weight / (height ** 2)

def get_category(bmi):
    if bmi < 16:
        return "Severely Underweight (Possible Malnutrition)"
    elif bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal Weight"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def main():
    print("===== BMI CALCULATOR =====")

    while True:
        try:
            name = input("\nEnter your name: ")
            age = int(input("Enter your age: "))
            weight = float(input("Enter your weight (kg): "))
            height = float(input("Enter your height (meters): "))

            if age <= 0 or weight <= 0 or height <= 0:
                print("Please enter valid positive numbers.")
                continue

            bmi = get_bmi(weight, height)

            print("\n===== BMI RESULT =====")
            print("Name:", name)
            print("Age:", age)
            print(f"BMI: {bmi:.2f}")

            if age < 20:
                print("Category: Requires age-specific BMI assessment.")
            else:
                category = get_category(bmi)
                print("Category:", category)

            again = input("\nCalculate again? (yes/no): ").lower()

            if again != "yes":
                print("\nThank you for using BMI Calculator!")
                break

        except ValueError:
            print("Invalid input! Please enter numbers only.")

main()