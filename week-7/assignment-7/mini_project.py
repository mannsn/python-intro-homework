"""
Part 2: Mini-Project — Expense Report Generator
The file ../data/expenses.csv tracks personal spending across several categories. The example below shows the file's structure (it is truncated — the real file has more rows):
date,category,description,amount
2024-03-01,Food,Grocery store,54.30
2024-03-02,Transport,Bus pass,35.00
...
Write a program that analyzes this data and writes a formatted report to a new file. Follow these steps:

Use os.path.exists() to verify that ../data/expenses.csv exists before opening it. If it doesn't, print an error message and stop.
Read ../data/expenses.csv into a list of dictionaries using csv.DictReader.
Convert the amount field to float for each row.
Filter the list to only rows where category is "Food".
Calculate the total amount spent on Food.
Write a report to food_report.txt with this structure:
First line: Food Expense Report — generated [today's date as "Month DD, YYYY"]
One line per food expense: [date]: $[amount]
Last line: Total: $[total to 2 decimal places]
Hint: All values from csv.DictReader come back as strings. Remember to convert amount with float() before doing any math.
Optional: If you want extra practice, modify your program to work for any category, not just "Food". Running it for "Transport" should produce a transport_report.txt with the same format.
Save as: mini_project.py (and include food_report.txt to show your output)
"""

import os
import csv
from datetime import datetime

# Use os.path.exists() to verify that ../data/expenses.csv exists before opening it. If it doesn't, print an error message and stop.
if not os.path.exists("../data/expenses.csv"):
    print("Input file ../data/expenses.csv not found ")
else:

    # Read ../data/expenses.csv into a list of dictionaries using csv.DictReader.  Columns: date,category,description,amount
    with open("../data/expenses.csv", "r") as file:

        # Get date
        todays_date = datetime.now().strftime("%B %d, %Y")
        report_header = f"Food Expense Report — generated [{todays_date}]"

        # Get input
        records = csv.DictReader(file)

        # Filter to one category
        food_items = [item for item in records if item["category"] == "Food"]

        report_rows = ""
        total_food_amount = 0

        #Loop thru input
        for row in food_items:

            # Convert the amount field to float for each row.
            amount = float(row["amount"])

            # One line per food expense: [date]: $[amount]
            report_rows = report_rows + f"\n{row['date']}: ${amount:.2f}"

            # Calculate the total amount spent on Food.
            total_food_amount = total_food_amount + amount

        # Last line: Total: $[total to 2 decimal places]
        report_total = f"\nTotal: ${total_food_amount:.2f}"

        # Write report
        with open("food_report.txt", "w") as outfile:
            outfile.write(report_header)
            outfile.write(report_rows)
            outfile.write(report_total)


"""
food_report.txt
Food Expense Report — generated [December 02, 2026]
Food Expense Report — generated [December 02, 2026]
2024-03-01: $54.30
2024-03-03: $8.75
2024-03-05: $42.00
2024-03-07: $67.20
2024-03-09: $13.40
Total: $185.65
"""
