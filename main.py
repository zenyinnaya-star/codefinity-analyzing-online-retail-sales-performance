import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load subset for performance
df = pd.read_csv("online_retail.csv")

# Your code starts here

# Create a new column 'TotalRevenue' as Quantity multiplied by UnitPrice
df['TotalRevenue'] = df['Quantity'] * df['UnitPrice']

# Group by Country and sum the total revenue to get revenue per country
country_revenue = (
    df.groupby('Country', as_index=False)
      .agg(TotalRevenueByCountry=('TotalRevenue', 'sum'))
)

# Merge the country revenue back into the original DataFrame
df = df.merge(country_revenue, on='Country', how='left')

# Display a sample of the updated DataFrame
print("DataFrame with TotalRevenue and TotalRevenueByCountry columns:")
print(df[['Country', 'Quantity', 'UnitPrice', 'TotalRevenue', 'TotalRevenueByCountry']].head())

# Optional: plot total revenue by country
plt.figure(figsize=(12,6))
sns.barplot(
    data=country_revenue.sort_values(by='TotalRevenueByCountry', ascending=False),
    x='TotalRevenueByCountry',
    y='Country',
    palette='viridis'
)
plt.title('Total Revenue by Country')
plt.xlabel('Total Revenue (GBP)')
plt.ylabel('Country')
plt.tight_layout()
plt.show()