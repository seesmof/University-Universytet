import matplotlib.pyplot as plt
import plotly.express as px
import bottleneck as bn
import pandas as pd

input_file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"

# Read the data from a CSV file.
data = pd.read_csv(input_file_path, sep=";")

# Select only the needed columns.
needed_cols = "Дата,Середня".split(",")
data = data[needed_cols]

# Convert the date into a datetime.
data["Дата"] = pd.to_datetime(data["Дата"], dayfirst=True)
print(data.head())

# Plot the average temperature.
fig = px.line(data_frame=data, y=data["Середня"])
fig.show()

# Apply the moving mean to the data.
WINDOW_SIZE = 3
result = bn.move_mean(data["Середня"].to_numpy(), window=WINDOW_SIZE)
data["Середня"] = result

# This line fixes the plot starting not from the beginning
# updated_fig = px.line(data_frame=data[2:], y=data["Середня"][2:])

# Plot the new average temperature.
updated_fig = px.line(data_frame=data, y=data["Середня"])
updated_fig.show()
