import pandas as pd
'''
df = pd.read_excel('filename')
print(df.describe())
df.isna().sum()
df = df.dropna() -> remove Nan rows
df = df.dropna(how='all') -> remove only if all cell in that row contains missing value

df.dropna(inplace=True) -> original df changed

df.dropna(subset=["Customer Name"], inplace=True)

df.dropna(subset=["Customer Name", "Sales"], how="any", inplace=True)

df.dropna(axis=1, how='any')

df = df.drop(columns=["Customer Name", "Customer ID", "Postal Code"])

print(df.describe())

df.duplicated().sum()
df[df.duplicated()]

df.loc[df.duplicated(), ["Order ID", "Customer Name", "Product Name", "Sales"] ]

df= df.drop_duplicates(keep="last")
df = df.drop_duplicates(subset=["Order Id", "Product ID"])


df.info()

summary = pd.DataFrame({'dtype':df.dtypes,})
print(summary)


df["Sales"] = df["Sales"].astype(float)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

df["Order Date"] = pd.to_datetime(df["Order Date"], format= "%m/%d/%y")


df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="mixed", ,dayfirst=False, errors="coerce")


df["Region"].unique()
df["Region"].value_counts()
df["Region"] = df["Region"].str.strip().lower()
df["Region"] = df["Region"].replace({"Wst":"West", "Cntral": "Central"})

text_columns = ["Region", "Category", "Segment", "Ship Mode"]

for col in text_columns:
    df[col] = df[col].str.strip().str.title()

#drop unnecessary columns for sales analysis

df = df.drop(columns=["Customer Name", "Customer ID", "Postal Code"]) 

sales_df = df[[ "Order ID", "Order Date", "Region", "Category", "Subcategory", "Sales]]

==========

df.groupby("Category")["Sales"].sum()
df.groupby("Region")["Sales"].sum()

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.month
monthly_sales = df.groupby("Month")["Sales"].sum()
monthly_sales

=================
top 10 product analysis

top_products = (

	df.groupby("Product Name")["Sales"]
	.sum()
	.sort_values(ascending=False)
	.head(10)
)

================

with pd.ExcelWriter("Business_Analysis_Report.xlsx") as writer:

    df.to_excel(
	writer,
	sheet_name="Cleaned Data"
	index=False
 )
    monthly_sales.to_excel(

	writer,
	sheet_name = "Montly Sales"
)
    top_products.to_excel(
	writer,
	sheet_name="Top Products"
)

   customer_sales.to_excel(
	writer,
	sheet_name="Customer Analysis"
)

=============
import matplotlib.pyplot as plt

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.show()
=======================

'''
df = pd.read_excel('./Student_Raw_Retail_Sales_Dataset.xlsx')
print(df.head())


summary = pd.DataFrame({'dtype':df.dtypes,})
# print(summary)

import matplotlib.pyplot as plt

plt.plot([1,2,3,4],[2,4,8,10])

plt.show()

