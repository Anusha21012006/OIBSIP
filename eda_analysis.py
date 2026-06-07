import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("retail_sales_dataset.csv")

# Display First 5 Rows
print(df.head())

# Dataset Information
print(df.info())

# Check Missing Values
print(df.isnull().sum())

# Basic Statistics
print(df.describe())

# -----------------------------
# Graph 1: Sales by Gender
# -----------------------------
sns.countplot(x='Gender', data=df)
plt.title("Sales by Gender")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()

# -----------------------------
# Graph 2: Age Distribution
# -----------------------------
plt.hist(df['Age'], bins=20)
plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Count")
plt.show()

# -----------------------------
# Graph 3: Product Category Sales
# -----------------------------
sns.countplot(x='Product Category', data=df)
plt.title("Product Category Sales")
plt.xlabel("Product Category")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.show()

# -----------------------------
# Graph 4: Total Amount by Product Category
# -----------------------------
plt.figure(figsize=(8,5))
sns.barplot(x='Product Category', y='Total Amount', data=df)
plt.title("Total Amount by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Amount")
plt.show()

# -----------------------------
# Graph 5: Quantity Purchased by Gender
# -----------------------------
plt.figure(figsize=(6,4))
sns.barplot(x='Gender', y='Quantity', data=df)
plt.title("Quantity Purchased by Gender")
plt.xlabel("Gender")
plt.ylabel("Quantity")
plt.show()