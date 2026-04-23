import random
import pandas as pd
import numpy as np
import math


def generate_data(n):
    data = []

    for i in range(1, n + 1):
        m = random.randint(0, 100)
        a = random.randint(0, 100)
        ass = random.randint(0, 50)

        p = (m * 0.6 + ass * 0.4) * math.log(a + 1)
        data.append((i, m, a, ass, p))

    return data


def classify_students(data):
    d = {"At Risk": [], "Average": [], "Good": [], "Top Performer": []}

    for x in data:
        id, m, a, ass, p = x

        if m < 40 or a < 50:
            d["At Risk"].append(id)

        elif m <= 70:
            d["Average"].append(id)

        elif m <= 90:
            d["Good"].append(id)

        else:
            d["Top Performer"].append(id)

    return d


# Main
data = generate_data(10)
result = classify_students(data)

print("Student Data:")
for row in data:
    print(row)

print("\nClassification:")
for key, value in result.items():
    print(key, ":", value)