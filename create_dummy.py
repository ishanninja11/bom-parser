import pandas as pd

# 1. Define the data as a list of dictionaries (Rows)
data = [
    {"Item No": 1, "MPN": "RC0603FR-0710KL", "Desc": "Resistor 10k", "Qty": 10},
    {"Item No": 2, "MPN": "CC0402KRX7R9BB104", "Desc": "Capacitor 0.1uF", "Qty": 20},
    {"Item No": 3, "MPN": "SN74LVC1G08DBVR", "Desc": "AND Gate IC", "Qty": 5},
    {"Item No": 4, "MPN": "NE555DR", "Desc": "Timer IC", "Qty": 2},
]

# 2. Create the DataFrame
df = pd.DataFrame(data)

# 3. Save to Excel
# We use 'index=False' so it doesn't add an extra column of numbers
df.to_excel("test_bom.xlsx", index=False)

print("test_bom.xlsx has been created!")