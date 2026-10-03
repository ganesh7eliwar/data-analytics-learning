# Writing Files & Exporting Clean Data

# Hands-On Practice
# Q1 — Write a Text Report
# Create:
# sales_report.txt

# containing:
# Sales Report
# Total Sales: 355000
# Average Sales: 118333.33

# Use:
# with open(...)

import csv

with open('sales_report.txt', 'w', newline='') as file:
  writer = csv.writer(file)

  writer.writerow(['Sales Report'])
  writer.writerow(['Total Sales: 355000'])
  writer.writerow(['Average Sales: 118333.33'])
