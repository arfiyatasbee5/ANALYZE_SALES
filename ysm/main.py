import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("ysmclean.xlsx")

print("First 5 rows of the dataset:")
print(df.head())

negative_stockgap = df[df['Stock Gap'] < 0]
print("\nRows with negative Stock Gap:")
print(negative_stockgap)
negative_stockgap.to_excel("negative_stockgap.xlsx", index=False)

df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month

monthly_sales = df.groupby('Month')['Units_Sold'].sum()
print("\nMonthly Sales (Units Sold):")
print(monthly_sales)
monthly_sales.to_excel("monthly_sales.xlsx")

pivot_table = df.pivot_table(index='Product', values='Revenue', aggfunc='sum')
print("\nPivot Table - Revenue by Product:")
print(pivot_table)
pivot_table.to_excel("pivot_revenue_by_product.xlsx")

region_revenue = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
print("\nRevenue by Region:")
print(region_revenue)
region_revenue.to_excel("region_revenue.xlsx")

top_products = df.groupby('Product')['Units_Sold'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Products (by Units Sold):")
print(top_products)
top_products.to_excel("top_products.xlsx")

avg_price = df.groupby('Product')['Unit_Price'].mean().round(2)
print("\nAverage Unit Price per Product:")
print(avg_price)
avg_price.to_excel("avg_unit_price.xlsx")

below_reorder = df[df['Stock_Level'] < df['Reorder_Point']]
print("\nProducts below Reorder Point:")
print(below_reorder[['Product', 'Stock_Level', 'Reorder_Point']])
below_reorder.to_excel("below_reorder.xlsx", index=False)

summary = df.describe(include='all')
print("\nDataset Summary:")
print(summary)
summary.to_excel("dataset_summary.xlsx")

monthly_revenue = df.groupby('Month')['Revenue'].sum()
print("\nMonthly Revenue:")
print(monthly_revenue)
monthly_revenue.to_excel("monthly_revenue.xlsx")

region_units = df.groupby('Region')['Units_Sold'].sum()
print("\nUnits Sold by Region:")
print(region_units)
region_units.to_excel("region_units_sold.xlsx")

product_region_sales = df.pivot_table(index='Product', columns='Region', values='Revenue', aggfunc='sum').fillna(0)
print("\nRevenue by Product and Region:")
print(product_region_sales)
product_region_sales.to_excel("product_region_revenue.xlsx")

product_region_units = df.pivot_table(index='Product', columns='Region', values='Units_Sold', aggfunc='sum').fillna(0)
print("\nUnits Sold by Product and Region:")
print(product_region_units)
product_region_units.to_excel("product_region_units.xlsx")

yearly_sales = df.groupby(df['Date'].dt.year)['Revenue'].sum()
print("\nYearly Revenue:")
print(yearly_sales)
yearly_sales.to_excel("yearly_revenue.xlsx")

product_stats = df.groupby('Product').agg({'Units_Sold':'sum','Revenue':'sum','Unit_Price':'mean'}).round(2)
print("\nProduct Statistics:")
print(product_stats)
product_stats.to_excel("product_stats.xlsx")

region_stats = df.groupby('Region').agg({'Units_Sold':'sum','Revenue':'sum','Stock_Level':'mean'}).round(2)
print("\nRegion Statistics:")
print(region_stats)
region_stats.to_excel("region_stats.xlsx")

df['Revenue_per_Unit'] = df['Revenue'] / df['Units_Sold']
df.to_excel("ysmclean_with_revenue_per_unit.xlsx", index=False)

max_revenue_product = df.groupby('Product')['Revenue'].sum().idxmax()
print("\nProduct with Highest Revenue:", max_revenue_product)

max_units_region = df.groupby('Region')['Units_Sold'].sum().idxmax()
print("Region with Highest Units Sold:", max_units_region)

# Visualizations
plt.figure(figsize=(8,5))
monthly_sales.plot(kind='bar')
plt.title("Monthly Units Sold")
plt.xlabel("Month")
plt.ylabel("Units Sold")
plt.tight_layout()
plt.savefig("chart_monthly_units.png")
plt.close()

plt.figure(figsize=(8,5))
monthly_revenue.plot(kind='line', marker='o')
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("chart_monthly_revenue.png")
plt.close()

plt.figure(figsize=(8,5))
region_revenue.plot(kind='bar', color='orange')
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("chart_region_revenue.png")
plt.close()

plt.figure(figsize=(8,5))
top_products.plot(kind='barh', color='green')
plt.title("Top 10 Products by Units Sold")
plt.xlabel("Units Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig("chart_top_products.png")
plt.close()

plt.figure(figsize=(6,6))
region_units.plot(kind='pie', autopct='%1.1f%%')
plt.title("Units Sold Distribution by Region")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart_region_units_pie.png")
plt.close()