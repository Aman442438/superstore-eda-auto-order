# Corporate-Grade Deep EDA -- Step-By-Step Superstore Data Set

# Importing Important Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# 1. Import dataset
df = pd.read_csv("Superstore_Management_System.csv")
print(df.head())

# 2. Data types
print(df.dtypes)

# 3. Summary of dataset
print(df.info())

# 4. Column names
print(df.columns)

# 5. Null values check
print(df.isnull().sum())

# ============================================
# DATA QUALITY CHECK
# ============================================
print("\n=== DATA QUALITY ASSESSMENT ===")
missing_data = df.isnull().sum()
print("\nMissing Values:")
print(missing_data[missing_data > 0])
print(f"\nDuplicate Rows: {df.duplicated().sum()}")

# ============================================
# DATA TYPE CONVERSION
# ============================================
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])
print("\nDate columns converted:")
print(f"Order Date: {df['Order Date'].dtype}")
print(f"Ship Date: {df['Ship Date'].dtype}")

# ============================================
# UNIVARIATE ANALYSIS - CATEGORICAL VARIABLES
# ============================================
print("\n=== CATEGORICAL VARIABLES ===\n")
categorical_cols = ['Customer Segment', 'Category', 'Region', 'Payment Mode', 'Delivery Status', 'Auto Reorder']

for col in categorical_cols:
    print(f"\n--- {col} ---")
    print(df[col].value_counts())
    plt.figure(figsize=(6, 6))
    df[col].value_counts().plot(kind='bar', color='skyblue')
    plt.title(f'Distribution of {col}')
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

# ============================================
# UNIVARIATE ANALYSIS - NUMERICAL VARIABLES
# ============================================
print("\n=== NUMERICAL VARIABLES ===\n")
numerical_cols = ['Quantity', 'Unit Price', 'Discount (%)', 'Sales Amount', 'Cost Price',
                   'Profit', 'Stock Left', 'Reorder Quantity']

for col in numerical_cols:
    print(f"\n--- {col} ---")
    print(f"Mean: {df[col].mean():.2f}")
    print(f"Median: {df[col].median():.2f}")
    print(f"Std Dev: {df[col].std():.2f}")
    print(f"Min: {df[col].min():.2f}")
    print(f"Max: {df[col].max():.2f}")

    plt.figure(figsize=(8, 4))
    plt.subplot(1, 2, 1)
    df[col].hist(bins=30, color='lightgreen', alpha=0.7)
    plt.title(f'Distribution of {col}')
    plt.subplot(1, 2, 2)
    df.boxplot(column=col)
    plt.title(f'Boxplot of {col}')
    plt.tight_layout()
    plt.show()

# ============================================
# BIVARIATE ANALYSIS - SALES & PROFIT BY CATEGORY
# ============================================
print("\n=== SALES & PROFIT BY CATEGORY ===\n")
category_performance = df.groupby('Category').agg({
    'Sales Amount': 'sum',
    'Profit': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Order Count'})
category_performance['Profit Margin'] = (category_performance['Profit'] / category_performance['Sales Amount']) * 100
print(category_performance)

fig, axes = plt.subplots(2, 2, figsize=(15, 12))
category_performance['Sales Amount'].plot(kind='bar', ax=axes[0, 0], color='blue', alpha=0.7)
axes[0, 0].set_title('Total Sales by Category')
category_performance['Profit'].plot(kind='bar', ax=axes[0, 1], color='green', alpha=0.7)
axes[0, 1].set_title('Total Profit by Category')
category_performance['Profit Margin'].plot(kind='bar', ax=axes[1, 0], color='orange', alpha=0.7)
axes[1, 0].set_title('Profit Margin by Category (%)')
category_performance['Order Count'].plot(kind='bar', ax=axes[1, 1], color='red', alpha=0.7)
axes[1, 1].set_title('Order Count by Category')
plt.tight_layout()
plt.show()

# ============================================
# REGIONAL PERFORMANCE
# ============================================
print("\n=== REGIONAL PERFORMANCE ===\n")
regional_performance = df.groupby('Region').agg({
    'Sales Amount': 'sum',
    'Profit': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Order Count'})
regional_performance['Profit Margin'] = (regional_performance['Profit'] / regional_performance['Sales Amount']) * 100
print(regional_performance)

plt.figure(figsize=(12, 8))
plt.subplot(2, 2, 1)
regional_performance['Sales Amount'].plot(kind='pie', autopct='%1.1f%%')
plt.title('Sales Distribution by Region')
plt.subplot(2, 2, 2)
regional_performance['Profit'].plot(kind='pie', autopct='%1.1f%%')
plt.title('Profit Distribution by Region')
plt.subplot(2, 2, 3)
sns.barplot(x=regional_performance.index, y='Order Count', data=regional_performance)
plt.title('Order Count by Region')
plt.subplot(2, 2, 4)
sns.barplot(x=regional_performance.index, y='Profit Margin', data=regional_performance)
plt.title('Profit Margin by Region (%)')
plt.tight_layout()
plt.show()

# ============================================
# TIME SERIES ANALYSIS
# ============================================
print("\n=== TIME SERIES ANALYSIS ===\n")
df['Order Month'] = df['Order Date'].dt.to_period('M')
df['Order Year'] = df['Order Date'].dt.year

monthly_trends = df.groupby('Order Month').agg({
    'Sales Amount': 'sum',
    'Profit': 'sum',
    'Order ID': 'count'
}).rename(columns={'Order ID': 'Order Count'})
print("Monthly Trends:")
print(monthly_trends.tail(10))

plt.figure(figsize=(15, 10))
plt.subplot(3, 1, 1)
monthly_trends['Sales Amount'].plot(kind='line', color='blue', marker='o')
plt.title('Monthly Sales Trend')
plt.grid(True)
plt.subplot(3, 1, 2)
monthly_trends['Profit'].plot(kind='line', color='green', marker='o')
plt.title('Monthly Profit Trend')
plt.grid(True)
plt.subplot(3, 1, 3)
monthly_trends['Order Count'].plot(kind='line', color='red', marker='o')
plt.title('Monthly Order Count Trend')
plt.grid(True)
plt.tight_layout()
plt.show()

# ============================================
# CORRELATION ANALYSIS
# ============================================
print("\n=== CORRELATION ANALYSIS ===\n")
numerical_df = df[['Quantity', 'Unit Price', 'Discount (%)', 'Sales Amount', 'Cost Price', 'Profit']]
correlation_matrix = numerical_df.corr()
print("Correlation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, square=True, linewidths=0.5)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

# ============================================
# CUSTOMER SEGMENT ANALYSIS
# ============================================
print("\n=== CUSTOMER SEGMENT ANALYSIS ===\n")
segment_analysis = df.groupby('Customer Segment').agg({
    'Sales Amount': ['sum', 'mean'],
    'Profit': ['sum', 'mean'],
    'Order ID': 'count',
    'Discount (%)': 'mean'
}).round(2)
segment_analysis.columns = ['Total Sales', 'Avg Sales', 'Total Profit', 'Avg Profit', 'Order Count', 'Avg Discount']
print(segment_analysis)

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
segment_analysis['Total Sales'].plot(kind='bar', ax=axes[0, 0], color='lightblue')
axes[0, 0].set_title('Total Sales by Customer Segment')
segment_analysis['Total Profit'].plot(kind='bar', ax=axes[0, 1], color='lightgreen')
axes[0, 1].set_title('Total Profit by Customer Segment')
segment_analysis['Avg Profit'].plot(kind='bar', ax=axes[1, 0], color='orange')
axes[1, 0].set_title('Avg Profit by Customer Segment')
segment_analysis['Avg Discount'].plot(kind='bar', ax=axes[1, 1], color='red')
axes[1, 1].set_title('Avg Discount by Customer Segment')
plt.tight_layout()
plt.show()
