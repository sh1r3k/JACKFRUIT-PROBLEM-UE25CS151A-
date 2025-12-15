import sys

def calculate_bmi(weight_kg, height_m):
    """Calculates BMI using the formula: weight / (height * height)"""
    # Simple check to prevent division by zero or negative values
    if height_m <= 0 or weight_kg <= 0:
        return None, "Invalid input: Weight and Height must be positive numbers."
    
    # Calculate BMI
    bmi = weight_kg / (height_m ** 2)
    
    # Classify BMI
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 25.0:
        category = "Normal Weight"
    elif 25.0 <= bmi < 30.0:
        category = "Overweight"
    else: # bmi >= 30.0
        category = "Obese"
        
    return bmi, category

def main():
    """Main function to handle user input and output"""
    print("--- Body Mass Index (BMI) Calculator ---")
    
    try:
        # Get weight input
        weight_str = input("Enter your weight in kilograms (kg): ")
        weight = float(weight_str)
        
        # Get height input
        height_str = input("Enter your height in meters (m): ")
        height = float(height_str)
        
    except ValueError:
        print("\n[ERROR] Invalid input. Please enter valid numerical values.")
        sys.exit(1)

    # Perform calculation and classification
    bmi, classification = calculate_bmi(weight, height)
    
    print("\n--- Results ---")
    
    if bmi is None:
        print(classification) # Prints the error message from the function
    else:
        # Format BMI to two decimal places
        print(f"Calculated BMI: {bmi:.2f}")
        print(f"Classification: {classification}")
        print("-" * 15)

if __name__ == "__main__":
    main()