import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    f1_score,
    mean_absolute_error,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

description_converter = {
    "Невідомо": 0,
    "Туман": 1,
    "Хмарно": 2,
    "Похмуро": 3,
    "Дощ (слабкий)": 4,
    "Дощ (помірний)": 5,
    "Злива (слабка)": 6,
    "Сніг (слабкий)": 7,
}

# Load the data
file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"
data = pd.read_csv(file_path, sep=";")

# Extract X and Y columns
y_column = "Опис"
needed_columns = "Опади".split(",")
y = data[y_column]
y = pd.Series([description_converter[value] for value in y.to_list()])
x = data[needed_columns]

# Split the data into train and test
x_train, x_test, y_train, y_test = train_test_split(x, y)

# Create a K Nearest Neighbors model; teach it
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(x_train, y_train)

# Create Logistic Regression model, teach that
logistic = LogisticRegression()
logistic.fit(x_train, y_train)

knn_result = knn.predict(x_test)
logistic_result = logistic.predict(x_test)

knn_mae = mean_absolute_error(y_test, knn_result)
logistic_mae = mean_absolute_error(y_test, logistic_result)
print(f"{knn_mae = }")
print(f"{logistic_mae = }")

knn_f1 = f1_score(y_test, knn_result, average="weighted")
logistic_f1 = f1_score(y_test, logistic_result, average="weighted")
print(f"{knn_f1 = }")
print(f"{logistic_f1 = }")
