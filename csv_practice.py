# Reflection
# Excel is good for quick looks, but every step is done by hand.
# Python can redo the same steps on new files in seconds, with fewer mistakes.
# Excel is better for seeing the data and making fast charts without code.
#
# A store could add one line to a log each night with daily sales.
# Append mode adds the new line at the end and keeps the old ones.
# Write mode would erase past days, but append builds a full history.

import csv
from datetime import datetime

SALES_FILE = "data/sales.csv"
CLEANED_FILE = "data/cleaned.csv"
LOG_FILE = "data/run_log.txt"


# Exercise 1
print("=== Exercise 1 ===")
with open(SALES_FILE, "r", newline="") as f:
    all_rows = list(csv.reader(f))
print(f"Opened {SALES_FILE} with no errors.")
print(f"Header: {all_rows[0]}")
print(f"Data rows: {len(all_rows) - 1}")
print()


# Exercise 2
print("=== Exercise 2 ===")
with open(SALES_FILE, "r", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)  # every value is a string
print()


# Exercise 3
print("=== Exercise 3 ===")
with open(SALES_FILE, "r", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print(f"Header: {header}")
    for row in reader:
        print(row)
print()


# Exercise 4
print("=== Exercise 4 ===")
total_revenue = 0
with open(SALES_FILE, "r", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        product = row[0]
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity
        total_revenue += line_total
        print(f"{product}: {quantity} units × ${price:.2f} = ${line_total:.2f}")
print(f"Total revenue: ${total_revenue:.2f}")
print()


# Exercise 5
print("=== Exercise 5 ===")
original_count = 0
written_count = 0
with open(SALES_FILE, "r", newline="") as infile, \
     open(CLEANED_FILE, "w", newline="") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for row in reader:
        original_count += 1
        price = float(row[1])
        quantity = int(row[2])
        line_total = price * quantity
        if line_total > 100:
            writer.writerow([row[0], f"{price:.2f}", quantity, f"{line_total:.2f}"])
            written_count += 1
print(f"Wrote {written_count} of {original_count} rows to {CLEANED_FILE}")
print()


# Exercise 6
print("=== Exercise 6 ===")
# csv.reader is fine for small files where you know the column order.
# DictReader is better when columns may move, since you use names, not numbers.
dict_total = 0
with open(SALES_FILE, "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        price = float(row["price"])
        quantity = int(row["quantity"])
        line_total = price * quantity
        dict_total += line_total
        print(f"{row['product']}: {quantity} units × ${price:.2f} = ${line_total:.2f}")
print(f"Total revenue: ${dict_total:.2f}")
if round(dict_total, 2) == round(total_revenue, 2):
    print("Same total as Exercise 4.")
else:
    print("Totals do not match Exercise 4.")
print()


# Exercise 7
print("=== Exercise 7 ===")
summary = {}
with open(SALES_FILE, "r", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        product = row["product"]
        line_total = float(row["price"]) * int(row["quantity"])
        summary[product] = summary.get(product, 0) + line_total
for product in sorted(summary):
    print(f"{product}: ${summary[product]:.2f}")
print()


# Exercise 8
print("=== Exercise 8 ===")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open(LOG_FILE, "a") as log:
    log.write(f"{timestamp} - Total revenue: ${total_revenue:.2f}\n")
print(f"Added a line to {LOG_FILE}")
with open(LOG_FILE, "r") as log:
    print(f"The log now has {len(log.readlines())} entries.")
