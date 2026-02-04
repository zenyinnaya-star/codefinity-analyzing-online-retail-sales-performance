This file is a merged representation of the entire codebase, combined into a single document

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block or first three lines for files with .csv extensions

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- This file includes only .ipynb and .csv file contents in full or partial form
- All other file types are represented only through the directory structure
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files

# Directory Structure

````
./
fs_report.md
main.py
online_retail.csv
````

# Files

## File: online_retail.csv
````
,InvoiceNo,StockCode,Description,Quantity,InvoiceDate,UnitPrice,CustomerID,Country
0,536370,22728,ALARM CLOCK BAKELIKE PINK,24,01.12.2010 08:45,3.75,12583.0,France
1,536370,22727,ALARM CLOCK BAKELIKE RED ,24,01.12.2010 08:45,3.75,12583.0,France
````

## File: main.py
````
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here

# Create a new column 'TotalRevenue' as Quantity multiplied by UnitPrice
df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']

# Drop rows where CustomerID is missing
df_clean = df.dropna(subset=['CustomerID'])

# Convert CustomerID to integer for grouping
df_clean['CustomerID'] = df_clean['CustomerID'].astype(int)

# Calculate total spend and number of orders per customer
customer_stats = (
    df_clean
    .groupby('CustomerID')
    .agg(
        TotalSpend=('TotalRevenue', 'sum'),
        OrderCount=('InvoiceNo', pd.Series.nunique)
    )
    .reset_index()
)

# Calculate average order value per customer
customer_stats['AvgOrderValue'] = customer_stats['TotalSpend'] / customer_stats['OrderCount']

# Print customer spending behavior
print("Customer Spending Behavior:")
print(customer_stats.head())

# Identify top 5 customers by total spend
top_customers = customer_stats.sort_values(by='TotalSpend', ascending=False).head(5)
print("\nTop 5 Customers by Total Spend:")
print(top_customers[['CustomerID', 'TotalSpend']])

# Plot total spend of top 5 customers
plt.figure(figsize=(8,5))
sns.barplot(data=top_customers, x='CustomerID', y='TotalSpend', palette='coolwarm')
plt.title('Top 5 Customers by Total Spend')
plt.xlabel('Customer ID')
plt.ylabel('Total Spend (GBP)')
plt.tight_layout()
plt.show()````
