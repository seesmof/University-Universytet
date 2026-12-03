import numpy as np
import pandas as pd

# 1 Отримання даних
file_path = r"C:\work\University-Universytet\51MN Metologija naukovyh doslidjen\3\komyshuvakha-weather.csv"
data = pd.read_csv(file_path, sep=";")

needed_columns = "Макс,Мін,Середня,Опади,Вітер макс,Вітер сер".split(",")
data = data[needed_columns]

for i, column in enumerate(needed_columns):
    print(f'\n{i+1}. Стовпець під назвою "{column}":')

    current_data = data[column]
    count = len(current_data)
    average = current_data.mean()
    median = current_data.median()
    std = current_data.std()

    print(f"- Число спостережень: {count}")
    print(f"- Середє: {average:.2f}")
    print(f"- Медіана: {median:.2f}")
    print(f"- Стандартне відхилення: {std:.2f}")

"""
# 7 Метрики
initial_data = data["AvgTemp"].to_numpy()
result = np.array(formatted_result)
mae = np.mean(np.abs(initial_data - result))
print(f"\nОбчислена середня абсолютна похибка:\n{mae}")

# 8 Збереження результатів
results = {
    "initial_temperature": list(int(value) for value in initial_data),
    "moving_average_applied": formatted_result,
    "mae": mae,
}
output_file_name = "results.json"
output_file_path = os.path.join(current_dir, output_file_name)
with open(output_file_path, encoding="utf-8", mode="w") as f:
    json.dump(results, f)
print("\nДані записані у файл JSON.")
"""
