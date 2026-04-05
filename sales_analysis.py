import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv")

print("Dataset Preview:")
print(df.head())

# Basic info
print("\nDataset Info:")
print(df.info())

# Check for missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Total sales by product
product_sales = df.groupby("Product")["Sales"].sum()
print("\nTotal Sales by Product:")
print(product_sales)

# Total profit by product
product_profit = df.groupby("Product")["Profit"].sum()
print("\nTotal Profit by Product:")
print(product_profit)

# Best selling product
top_product = product_sales.idxmax()
print("\nTop Performing Product:", top_product)

# Insight
print(f"\nInsight: {top_product} is the top-performing product with the highest sales.")

# Plot sales by product (with values on bars)
plt.figure()
bars = product_sales.plot(kind='bar')
plt.title("Total Sales by Product (Q1 Analysis)")
plt.xlabel("Product")
plt.ylabel("Sales")

# Add value labels on bars
for i, value in enumerate(product_sales):
    plt.text(i, value, str(value), ha='center', va='bottom')

plt.tight_layout()
plt.savefig("sales_by_product.png")
plt.show()

# Plot monthly sales trend
monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure()
monthly_sales.plot(kind='line', marker='o')
plt.title("Monthly Sales Trend (Q1)")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()
