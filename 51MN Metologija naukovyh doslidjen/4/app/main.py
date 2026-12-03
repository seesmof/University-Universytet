import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    classification_report,
    confusion_matrix,
    f1_score,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Load the data
file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"
data = pd.read_csv(file_path, sep=";")

# Extract X and Y columns
y_column = "Опис"
needed_columns = "Опади".split(",")
y = data[y_column]
x = data[needed_columns]

# Split the data into train and test
x_train, x_test, y_train, y_test = train_test_split(x, y)

# Create a K Nearest Neighbors model; teach it
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(x_train, y_train)

# Predict the results; calculate the report
result = knn.predict(x_test)
report = classification_report(y_test, result, labels=y_test.unique(), zero_division=0)
print(report)

f1 = f1_score(y_test, result, average="weighted")
print(f1)

# Draw a confusion matrix
matrix = confusion_matrix(y_test, result, labels=knn.classes_)
matrix_display = ConfusionMatrixDisplay(
    confusion_matrix=matrix, display_labels=knn.classes_
)
matrix_display.plot(xticks_rotation=45)
plt.tight_layout()

# Display it
plt.show()
