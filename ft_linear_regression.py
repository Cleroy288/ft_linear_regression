import json
import csv
import sys

def load_data_from_csv():
    """
    Load training data from data.csv file
    Returns two lists: mileage and price values
    """
    mileage_data = []
    price_data = []

    try:
        with open("data.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                mileage_data.append(float(row["km"]))
                price_data.append(float(row["price"]))

    except FileNotFoundError:
        print("Error: data.csv file not found")
        sys.exit(1)
    except (ValueError, KeyError) as e:
        print(f"Error: Invalid data format - {e}")
        sys.exit(1)

    # not empty
    if not mileage_data or not price_data:
        print("Error: No data found in data.csv")
        sys.exit(1)

    # lengths match
    if len(mileage_data) != len(price_data):
        print("Error: Mismatched data lengths in data.csv")
        sys.exit(1)

    # negative values
    if min(mileage_data) < 0 or min(price_data) < 0:
        print("Error: Negative values found in data.csv")
        sys.exit(1)

    # check data has variation (prevents division by zero)
    if min(mileage_data) == max(mileage_data) or min(price_data) == max(price_data):
        print("Error: Data values are identical - cannot train model")
        sys.exit(1)

    return mileage_data, price_data

def normalize(values):
    """
    Normalize values to [0,1] range using min-max normalization
    Returns normalized list, min value, and max value
    """
    min_val = min(values)
    max_val = max(values)

    normalized = []
    for v in values:
        norm_val = (v - min_val) / (max_val - min_val) # min max formula
        normalized.append(norm_val)

    return normalized, min_val, max_val


def train_linear_regression(mileage, price, learning_rate, iterations):
    """
    Train linear regression model using gradient descent algorithm
    Takes normalized mileage and price lists
    Returns trained theta0 and theta1 parameters
    Uses gradient descent formulas from subject
    """
    # initialize parameters to zero
    theta0 = 0.0
    theta1 = 0.0

    # get number of data points
    m = len(mileage)

    # training loop
    for i in range(iterations):
        sum_errors = 0.0
        sum_errors_mileage = 0.0

        # calculate errors for each data point
        for j in range(m):
            # estimate price with current parameters
            estimated_price = theta0 + theta1 * mileage[j]

            # calculate error
            error = estimated_price - price[j]

            # accumulate error sum
            sum_errors += error

            # accumulate error * mileage sum
            sum_errors_mileage += error * mileage[j]

        # calculate gradient for theta0
        tmp_theta0 = learning_rate * (1.0 / m) * sum_errors

        # calculate gradient for theta1
        tmp_theta1 = learning_rate * (1.0 / m) * sum_errors_mileage

        # update theta0
        theta0 = theta0 - tmp_theta0

        # update theta1
        theta1 = theta1 - tmp_theta1

    # return trained parameters
    return theta0, theta1


def main():
    """
    Main training function
    Loads data, normalizes it, trains model, denormalizes parameters
    Saves trained parameters to thetas.json file
    """
    learning_rate = 0.1
    iterations = 1000
    mileage, price = load_data_from_csv()

    ######################
    # normalization
    ######################
    mileage_norm, km_min, km_max = normalize(mileage)
    price_norm, price_min, price_max = normalize(price)
    
    ######################
    # train model
    ######################
    theta0_norm, theta1_norm = train_linear_regression(
        mileage_norm, price_norm, learning_rate, iterations
    )

    # denormalize theta1 & theta0
    theta1 = theta1_norm * (price_max - price_min) / (km_max - km_min)
    theta0 = price_min + theta0_norm * (price_max - price_min) - theta1 * km_min

    # save 
    parameters = {"theta0": theta0, "theta1": theta1}
    with open("thetas.json", "w") as file:
        json.dump(parameters, file)

    print(f"params: theta0 = {theta0:.6f}, theta1 = {theta1:.6f}")


if __name__ == "__main__":
    main()
