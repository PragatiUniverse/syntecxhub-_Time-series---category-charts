import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("salesdata.csv")


df["Date"] = pd.to_datetime(df["Date"])

# Monthly Sales Aggregation

monthly_sales = df.resample("M", on="Date")["Sales"].sum()

plt.figure()
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Trend")
plt.grid(True)
plt.savefig("monthly_sales.png")
plt.show()

# Quarterly Sales Aggregation

quarterly_sales = df.resample("Q", on="Date")["Sales"].sum()

plt.figure()
plt.bar(quarterly_sales.index.astype(str), quarterly_sales.values)
plt.xlabel("Quarter")
plt.ylabel("Sales")
plt.title("Quarterly Sales Trend")
plt.savefig("quarterly_sales.png")
plt.show()

# Category-wise Sales (Bar Chart)

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure()
category_sales.plot(kind="bar")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Sales by Category")
plt.savefig("category_sales.png")
plt.show()

# Category-wise Sales Share (Pie Chart)

plt.figure()
category_sales.plot(kind="pie", autopct="%1.1f%%", startangle=90)
plt.ylabel("")
plt.title("Category-wise Sales Share")
plt.savefig("category_share.png")
plt.show()


# Summary Output

print("Charts generated successfully:")
print("- monthly_sales.png")
print("- quarterly_sales.png")
print("- category_sales.png")
print("- category_share.png")

