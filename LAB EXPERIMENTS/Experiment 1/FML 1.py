import csv
data = [
    ["Sky", "AirTemp", "Humidity", "Wind", "Water", "Forecast", "EnjoySport"],
    ["Sunny", "Warm", "Normal", "Strong", "Warm", "Same", "Yes"],
    ["Sunny", "Warm", "High", "Strong", "Warm", "Same", "Yes"],
    ["Rainy", "Cold", "High", "Strong", "Warm", "Change", "No"],
    ["Sunny", "Warm", "High", "Strong", "Cool", "Change", "Yes"]
]
with open("enjoysport.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(data)
with open("enjoysport.csv", "r") as f:
    rows = list(csv.reader(f))
header = rows[0]
examples = rows[1:]
n = len(header) - 1
h = ['0'] * n
print("Initial hypothesis:", h)
for i, ex in enumerate(examples, 1):
    x = ex[:-1]
    label = ex[-1]
    if label == "Yes":
        for j in range(n):
            if h[j] == '0':
                h[j] = x[j]
            elif h[j] != x[j]:
                h[j] = '?'
    print(f"After example {i} ({label}):", h)
print("\nMost specific hypothesis:", h)
