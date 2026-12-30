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
examples = rows[1:]
n = len(rows[0]) - 1
def covers(h, x):
    return all(h[i] == '?' or h[i] == x[i] for i in range(n))
S = ['0'] * n
G = [['?'] * n]
print("S0:", S)
print("G0:", G)
for k, ex in enumerate(examples, 1):
    x, label = ex[:-1], ex[-1]
    if label == 'Yes':
        G = [g for g in G if covers(g, x)]
        for i in range(n):
            if S[i] == '0':
                S[i] = x[i]
            elif S[i] != x[i]:
                S[i] = '?'
    else:
        newG = []
        for g in G:
            if not covers(g, x):
                newG.append(g)
                continue
            for i in range(n):
                if g[i] == '?' and S[i] not in ('?', '0') and S[i] != x[i]:
                    h = g.copy()
                    h[i] = S[i]
                    newG.append(h)
        G = newG
    print(f"\nAfter example {k} ({label}):")
    print("S:", S)
    print("G:", G)
print("\nFinal Specific boundary S:", S)
print("Final General boundary G:", G)
