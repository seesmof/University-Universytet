import matplotlib.pyplot as plt
import pandas as pd

# Load the data
file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"
data = pd.read_csv(file_path, sep=";")

needed_columns = "Середня".split(",")
plt.hist(
    data[needed_columns],
    color="green",
    ec="black",
    label="Середня температура (градуси Цельсія)",
)
# Опис осей
plt.xlabel("Градуси Цельсія")
plt.ylabel("Кількість екземплярів")
# Легенда
plt.legend()
plt.show()
