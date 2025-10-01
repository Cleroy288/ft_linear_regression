import sys
import json


def load_thetas_from_json():
    """
    Load trained parameters from thetas.json file
    Returns theta0 and theta1 parameters
    Exits if file not found or invalid
    """
    try:
        with open("thetas.json", "r") as file:
            data = json.load(file)
            return data["theta0"], data["theta1"]
    except FileNotFoundError:
        print("Error: thetas.json not found")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading thetas: {e}")
        sys.exit(1)

def get_mileage_input():
    """
    Get mileage input from user with validation
    Returns validated mileage value as float
    """
    while True:
        try:
            mileage = float(input("Please enter a mileage: "))

            if mileage < 0:
                print("Error: Mileage cannot be negative.")
                continue
            return mileage

        except ValueError:
            print("Error: Invalid input. Please enter a valid number.")


def main():
    """
    Main prediction function
    Loads trained parameters from file
    Gets mileage from user
    Calculates and displays price prediction
    """
    print("Car Price Prediction Program")
    print("=" * 30)

    theta0, theta1 = load_thetas_from_json()

    print(f"Model parameters: theta0 = {theta0:.6f}, theta1 = {theta1:.6f}")

    mileage = get_mileage_input()

    price = theta0 + (theta1 * mileage)

    print(f"Estimated price for {mileage:.0f} km: {price:.2f}")


if __name__ == "__main__":
    main()
