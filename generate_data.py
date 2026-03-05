import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

routes = [
    "Hyderabad-Chennai",
    "Hyderabad-Bangalore",
    "Mumbai-Delhi",
    "Chennai-Bangalore",
    "Delhi-Kolkata"
]

data = []

start_date = datetime(2025, 1, 1)

for i in range(365):
    date = start_date + timedelta(days=i)
    for route in routes:
        passenger_count = random.randint(200, 1200)
        coaches = random.randint(10, 24)
        platform = random.randint(1, 10)
        holiday = 1 if date.weekday() >= 5 else 0
        
        data.append([
            f"T{random.randint(100,999)}",
            route,
            date,
            passenger_count,
            coaches,
            platform,
            holiday
        ])

df = pd.DataFrame(data, columns=[
    "Train_ID",
    "Route",
    "Date",
    "Passenger_Count",
    "Coaches",
    "Platform",
    "Weekend"
])

df.to_csv("railway_data.csv", index=False)

print("Dataset Generated Successfully!")