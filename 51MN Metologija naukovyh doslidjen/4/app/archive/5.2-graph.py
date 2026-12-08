import matplotlib.pyplot as plt
import pandas as pd

# Load the data
file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"
data = pd.read_csv(file_path, sep=";")

needed_columns = "Середня".split(",")
data = data[needed_columns]
plt.plot(data, label="Середня температура, градуси Цельсія", color="green")
plt.legend()
plt.xlabel("Дата")
plt.ylabel("Градуси Цельсія")
plt.show()
