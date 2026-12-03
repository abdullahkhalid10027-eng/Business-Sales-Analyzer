import pandas as pd

df=pd.read_csv('sales.csv')

print("Data Overview:")
print(df.head())
print("\nData Information:")
df.info()
# Convert Date into datetime format
df["Date"]=pd.to_datetime(df["Date"],errors="coerce")
# Convert Quantity and Price into numeric values
df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce")
df["Price"]=pd.to_numeric(df["Price"],errors="coerce")

df=df.drop_duplicates(subset=["OrderID"],keep="first")

df=df.dropna(subset=["OrderID","Date","Customer","Product","Quantity","Price"])
# Remove Invalid values
df=df[(df["Quantity"]>0)&(df["Price"]>=0)]

df["Revenue"]=df["Quantity"]*df["Price"]

# Total Revenue
total_sales=df["Revenue"].sum()


product_sales=df.groupby("Product")["Revenue"].sum()

best_product=product_sales.idxmax()

print("Best Product:",best_product)

customer_sales=df.groupby("Customer")["Revenue"].sum()
top_customer=customer_sales.idxmax()
print("Top Customer:",top_customer)

average_order=df["Revenue"].mean()
print(f'Average Order Value: ${average_order:.2f}')

# Best Months
df["Month"]=df["Date"].dt.to_period("M")

monthly_sales=df.groupby("Month")["Revenue"].sum()
best_month=monthly_sales.idxmax()
print("Best Month:",best_month)

# Report
product_report=df.groupby("Product",as_index=False).agg(
    Total_Quantity=("Quantity","sum"),
    Total_Revenue=("Revenue","sum"),
)

product_report=product_report.sort_values(by="Total_Revenue",ascending=False)
product_report.to_csv("product_report.csv",index=False)

monthly_report=df.groupby("Month",as_index=False)["Revenue"].sum().sort_values(by="Revenue",ascending=False)

monthly_report.to_csv("monthly_report.csv",index=False)

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Best Product",
        "Top Customer",
        "Average Order Value",
        "Best Month"
    ],
    "Value": [
        total_sales,
        best_product,
        top_customer,
        average_order,
        str(best_month)
    ]
})

summary.to_csv("sales_summary.csv", index=False)

print("\nReports generated successfully!")
