import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog
import os
import sys

# STEP 1: Select the company's CSV file

root = tk.Tk()
root.withdraw()

input_file = filedialog.askopenfilename(
    title="Select Business Data",
    filetypes=[("CSV Files", "*.csv")]
)

root.destroy()

if not input_file:
    print("No file selected!")
    sys.exit()

# STEP 2: Read the CSV file

try:
    df = pd.read_csv(input_file)

except Exception as e:
    print("Error reading file:", e)
    sys.exit()

if df.empty:
    print("The CSV file is empty!")
    sys.exit()

print("\nFILE LOADED SUCCESSFULLY!")

# STEP 3: Display available columns

print("\nAvailable columns:")

for i, column in enumerate(df.columns):
    print(i + 1, ".", column)

# STEP 4: Ask the user to select columns

x_col = input(
    "\nEnter the category column name: "
).strip()

y_col = input(
    "Enter the numerical column name: "
).strip()

if x_col not in df.columns or y_col not in df.columns:
    print("Invalid column name!")
    sys.exit()

if x_col == y_col:
    print("Please select two different columns!")
    sys.exit()

# STEP 5: Prepare the data

data = df[[x_col, y_col]].copy()

data[x_col] = data[x_col].astype("string").str.strip()

data[y_col] = pd.to_numeric(
    data[y_col], errors="coerce"
)

data = data.dropna(subset=[x_col, y_col])

data = data[data[x_col] != ""]

if data.empty:
    print("No valid data available!")
    sys.exit()

# STEP 6: Calculate statistics

total = data[y_col].sum()
average = data[y_col].mean()
median = data[y_col].median()
maximum = data[y_col].max()
minimum = data[y_col].min()
std_dev = data[y_col].std()

max_rows = data[data[y_col] == maximum]
min_rows = data[data[y_col] == minimum]

# STEP 7: Display statistical results

print("\n========== BUSINESS DATA REPORT ==========")

print("Total records:", len(data))
print("Total:", total)
print("Average:", round(average, 2))
print("Median:", round(median, 2))
print("Standard deviation:", round(std_dev, 2))

print("\nMaximum value:", maximum)

for _, row in max_rows.iterrows():
    print("Category:", row[x_col])

print("\nMinimum value:", minimum)

for _, row in min_rows.iterrows():
    print("Category:", row[x_col])

# STEP 8: Highlight maximum and minimum

colors = []

for value in data[y_col]:
    if maximum == minimum:
        colors.append("purple")
    elif value == maximum:
        colors.append("green")
    elif value == minimum:
        colors.append("red")
    else:
        colors.append("skyblue")

# STEP 9: Create the graph

plt.figure(figsize=(11, 6))

bars = plt.bar(
    data[x_col].astype(str),
    data[y_col],
    color=colors
)

plt.title("Business Data Analysis")
plt.xlabel(x_col)
plt.ylabel(y_col)

plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.legend(
    handles=[
        plt.Rectangle((0, 0), 1, 1, color="green"),
        plt.Rectangle((0, 0), 1, 1, color="red"),
        plt.Rectangle((0, 0), 1, 1, color="skyblue")
    ],
    labels=["Maximum", "Minimum", "Other values"]
)

# Add values above each bar

for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:g}",
        ha="center",
        va="bottom"
    )

plt.tight_layout()

# STEP 10: Save results

output_folder = os.path.join(
    os.path.dirname(input_file),
    "business_analysis_output"
)

os.makedirs(output_folder, exist_ok=True)

graph_file = os.path.join(
    output_folder, "business_graph.png"
)

report_file = os.path.join(
    output_folder, "statistics_report.txt"
)

cleaned_file = os.path.join(
    output_folder, "analyzed_data.csv"
)

plt.savefig(graph_file, dpi=300)

data.to_csv(cleaned_file, index=False)

# STEP 11: Save statistical report

with open(report_file, "w") as file:

    file.write("BUSINESS DATA ANALYSIS REPORT\n")
    file.write("=============================\n\n")

    file.write(f"Category column: {x_col}\n")
    file.write(f"Numerical column: {y_col}\n")
    file.write(f"Total records: {len(data)}\n")