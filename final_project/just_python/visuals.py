import sys
import os

# Add the download script's folder to Python's search path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'project', 'script'))

from download_csv import download_kaggle_dataset

# Build a data/ path relative to THIS script's location, not the terminal's location
data_path = os.path.join(os.path.dirname(__file__), 'data')

# Download (or re-download) the dataset and get the CSV patj
csv_files = download_kaggle_dataset("chadwambles/supermarket-sales", download_path=data_path)

if csv_files:
    csv_path = csv_files[0]
else:
    raise FileNotFoundError("No CSV file found after download.")


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(csv_path)

# cheking to know whether i need ro do any cleanign
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())


# creating the kpus
total_revenue = df['total_price'].sum()
total_transactions = len(df)
avg_sale_value = df['total_price'].mean()
total_quantity_sold = df['quantity'].sum()

kpis = [
    ("Total Revenue", f"₦{total_revenue:,.2f}"),
    ("Transactions", f"{total_transactions:,}"),
    ("Avg Sale Value", f"₦{avg_sale_value:,.2f}"),
    ("Quantity Sold", f"{total_quantity_sold:,}")
]

fig, axes = plt.subplots(1, 4, figsize=(14, 3))

for ax, (label, value) in zip(axes, kpis):
    ax.text(0.5, 0.6, value, fontsize=20, fontweight='bold', ha='center', color='#2E7D32')
    ax.text(0.5, 0.3, label, fontsize=12, ha='center', color='gray')
    ax.axis('off')

plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), 'kpi_cards.png'))
plt.show()


# visual 1 which is revenue bt bracnch
revenue_by_branch = df.groupby('branch')['total_price'].sum().reset_index()

plt.figure(figsize=(6, 4))
sns.barplot(data=revenue_by_branch, x='branch', y='total_price')
plt.title('Revenue by Branch')
plt.xlabel('Branch')
plt.ylabel('Revenue')
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), 'revenue_by_branch.png'))
plt.show()


# revenue by gender
revenue_by_gender = df.groupby('gender')['total_price'].sum().reset_index()

plt.figure(figsize=(4, 4))
plt.pie(
    revenue_by_gender['total_price'],
    labels=revenue_by_gender['gender'],
    autopct='%1.1f%%',
    startangle=90
)
plt.title('Revenue by Gender')
plt.axis('equal')
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), 'revenue_by_gender.png'))
plt.show()


# revenue by prodcut category
revenue_by_product_category = df.groupby('product_category')['total_price'].sum().reset_index()
revenue_by_product_category = revenue_by_product_category.sort_values(by='total_price', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(data=revenue_by_product_category, x='product_category', y='total_price')
plt.title('Revenue by Product Category')
plt.xlabel('Product Category')
plt.ylabel('Revenue')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), 'revenue_by_product_category.png'))
plt.show()


# best sellers by quantity
best_sellers = df.groupby('product_name')['quantity'].sum().reset_index()
best_sellers = best_sellers.sort_values(by='quantity', ascending=False)

plt.figure(figsize=(8, 6))
sns.barplot(data=best_sellers, y='product_name', x='quantity')
plt.title('Best Sellers by Quantity')
plt.xlabel('Quantity Sold')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(__file__), 'best_sellers_by_quantity.png'))
plt.show()