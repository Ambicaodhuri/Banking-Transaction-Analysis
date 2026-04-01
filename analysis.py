import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. LOAD DATA
# -------------------------------
df = pd.read_csv("transcations.csv")

print("===== DATASET PREVIEW =====")
print(df.head())

# -------------------------------
# 2. DATA CLEANING
# -------------------------------
# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Fix category names (salary → Salary)
df['Category'] = df['Category'].str.capitalize()

# -------------------------------
# 3. CATEGORY-WISE SPENDING
# -------------------------------
category_spending = df.groupby('Category')['Amount'].sum()

print("\n===== CATEGORY SPENDING =====")
print(category_spending)

# Bar Chart
category_spending.plot(kind='bar')
plt.title("Spending by Category")
plt.xlabel("Category")
plt.ylabel("Total Amount")
plt.show()

# -------------------------------
# 4. MONTHLY SPENDING
# -------------------------------
df['Month'] = df['Date'].dt.month
monthly_spending = df.groupby('Month')['Amount'].sum()

print("\n===== MONTHLY SPENDING =====")
print(monthly_spending)

# Line Chart
monthly_spending.plot(kind='line')
plt.title("Monthly Spending Trend")
plt.xlabel("Month")
plt.ylabel("Total Amount")
plt.show()

# -------------------------------
# 5. CUSTOMER-WISE SPENDING
# -------------------------------
customer_spending = df.groupby('Customer_ID')['Amount'].sum()

print("\n===== CUSTOMER SPENDING =====")
print(customer_spending)

# -------------------------------
# 6. TOP 5 TRANSACTIONS
# -------------------------------
top_transactions = df.sort_values(by='Amount', ascending=False).head(5)

print("\n===== TOP 5 TRANSACTIONS =====")
print(top_transactions)

# -------------------------------
# 7. PIE CHART (CATEGORY SHARE)
# -------------------------------
category_spending.plot(kind='pie', autopct='%1.1f%%')
plt.title("Category Distribution")
plt.ylabel("")  # remove default label
plt.show()