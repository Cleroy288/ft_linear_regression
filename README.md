# 🚗 ft_linear_regression

A **pure Python** implementation of linear regression using gradient descent to predict car prices based on mileage.

## 📋 Overview

This project implements a simple linear regression algorithm from scratch without using external machine learning libraries. It demonstrates the fundamental concepts of:
- Gradient descent optimization
- Data normalization
- Model training and prediction

The goal is to predict car prices using the formula:
```
estimatePrice(mileage) = θ₀ + (θ₁ × mileage)
```

## 🎯 Features

- ✅ Pure Python implementation (no NumPy, scikit-learn, or ML libraries)
- ✅ Gradient descent algorithm with proper normalization
- ✅ Clean, readable, and well-documented code
- ✅ Comprehensive data validation
- ✅ User-friendly command-line interface

## 📁 Project Structure

```
ft_linear_regression/
├── ft_linear_regression.py    # Training program
├── predict.py                  # Prediction program
├── data.csv                    # Training dataset
├── thetas.json                 # Saved model parameters
└── README.md                   # This file
```

## 🚀 Installation

This project uses **only Python standard library** - no external dependencies required!

Simply ensure you have Python 3.x installed:
```bash
python3 --version
```

## 📖 Usage

### 1. Train the Model

Run the training program to learn from the dataset:

```bash
python3 ft_linear_regression.py
```

This will:
- Load data from `data.csv`
- Normalize the data
- Train using gradient descent (1000 iterations, learning rate 0.1)
- Save parameters to `thetas.json`
- Display the trained θ₀ and θ₁ values

**Output example:**
```
params: theta0 = 8499.034526, theta1 = -0.021476
```

### 2. Make Predictions

Run the prediction program to estimate car prices:

```bash
python3 predict.py
```

Enter a mileage value when prompted:
```
Car Price Prediction Program
==============================
Model parameters: theta0 = 8499.034526, theta1 = -0.021476
Please enter a mileage: 100000
Estimated price for 100000 km: 6351.39
```

## 🧮 Algorithm

### Gradient Descent

The model uses gradient descent with these update formulas:

```
tmpθ₀ = learningRate × (1/m) × Σ(estimatePrice(mileage[i]) - price[i])
tmpθ₁ = learningRate × (1/m) × Σ((estimatePrice(mileage[i]) - price[i]) × mileage[i])

θ₀ = θ₀ - tmpθ₀
θ₁ = θ₁ - tmpθ₁
```

### Normalization

Data is normalized using min-max normalization to [0,1] range:
```
normalized = (value - min) / (max - min)
```

After training, parameters are denormalized back to the original scale.

## 📊 Data Format

The training data (`data.csv`) should be in CSV format with two columns:

```csv
km,price
240000,3650
139800,3800
150500,4400
...
```

- **km**: Mileage of the car (in kilometers)
- **price**: Price of the car (in currency units)

## ⚠️ Error Handling

The program validates:
- ✅ File existence
- ✅ Valid data format
- ✅ No empty datasets
- ✅ Data variation (prevents division by zero)
- ✅ No negative values
- ✅ User input validation

## 🛠️ Technical Details

**Hyperparameters:**
- Learning rate: `0.1`
- Iterations: `1000`

**Dependencies:**
- `json` - Save/load model parameters
- `csv` - Read training data
- `sys` - Error handling

All are part of Python's standard library!

## 📝 Example Session

```bash
# Train the model
$ python3 ft_linear_regression.py
params: theta0 = 8499.034526, theta1 = -0.021476

# Make predictions
$ python3 predict.py
Car Price Prediction Program
==============================
Model parameters: theta0 = 8499.034526, theta1 = -0.021476
Please enter a mileage: 50000
Estimated price for 50000 km: 7425.23

$ python3 predict.py
Car Price Prediction Program
==============================
Model parameters: theta0 = 8499.034526, theta1 = -0.021476
Please enter a mileage: 200000
Estimated price for 200000 km: 4203.88
```

## 🎓 Learning Objectives

This project demonstrates:
- Understanding of linear regression mathematics
- Implementation of gradient descent from scratch
- Importance of data normalization
- Model persistence (saving/loading parameters)
- Clean code practices and documentation

## 👨‍💻 Author

Created as part of the 42 School curriculum - Machine Learning module.

## 📄 License

Educational project - free to use and modify.
