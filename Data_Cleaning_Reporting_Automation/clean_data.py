import pandas as pd
import matplotlib.pyplot as plt
import os
df = pd.read_excel("Employee_Sales_Data.xlsx")
df["Sales"] = df["Sales"].fillna(df["Sales"].mean())
df["Rating"] = df["Rating"].fillna(df["Rating"].mean())
df = df.drop_duplicates()
df["Department"] = df["Department"].str.title()
df["Region"] = df["Region"].str.title()
df.to_excel("Cleaned_Data.xlsx", index=False)
summary = df.groupby("Department").agg({
    "Sales": ["sum", "mean"],
    "Rating": "mean"
})

summary.to_excel("Sales_Report.xlsx")
os.makedirs("charts", exist_ok=True)
dept_sales = df.groupby("Department")["Sales"].sum()
dept_sales.plot(kind="bar")
plt.title("Sales by Department")
plt.savefig("charts/sales_by_department.png")
plt.close()
region_sales = df.groupby("Region")["Sales"].sum()
region_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales by Region")
plt.ylabel("")
plt.savefig("charts/sales_by_region.png")
plt.close()
monthly_sales = df.groupby("Month")["Sales"].sum()
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.savefig("charts/monthly_sales_trend.png")
plt.close()

print("Project completed successfully!")