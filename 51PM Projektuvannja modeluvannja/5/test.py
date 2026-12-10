import random

temperature = random.uniform(33, 41)
heart_rate = random.randint(60, 100)
steps_number = random.randint(1_000, 10_000)
data = "|".join([f"{temperature:.2f}", str(heart_rate), str(steps_number)])
print(data)
