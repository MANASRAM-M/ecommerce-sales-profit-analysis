import pandas as pd

df=pd.read_csv(r"D:\Data Analytics\Main project 1\dataset\Ecommerce_Sales_Data_2024_2025.csv")

# df.head(10)
# print('--'*100)
# print(df.info())
# print('--'*100)
# print(df.describe())
# print('--'*100)
# print(df.isnull().sum())

# print(df.duplicated().sum())


df['Order Date']=pd.to_datetime(df['Order Date'])
# print(df.info())


# TOTAL SALES.

A1=(df['Sales'].sum())
# print(A1)




#Total Profit.

A2=(df['Profit'].sum())
# print(A2)




#Top Category.

A3=(df.groupby('Category')['Sales'].sum().sort_values(ascending=False))
# print(A3.head(10))



#Region Wise Sales.

A4=(df.groupby('Region')['Sales'].sum()
    .sort_values(ascending=False)
    )
# print(A4)



#Top products by Sales.

A5=(df.groupby('Product Name')['Sales'].sum()
    .sort_values(ascending=False)
    )
# print(A5.head(5))



#Top Products by Profit.

A6=(df.groupby('Product Name')['Profit'].sum()
    .sort_values(ascending=False)
    )
# print(A6.head(5))



#Save the cleaned Dataset.
df.to_csv(r"D:\Data Analytics\Main project 1\exports\Cleaned Data.csv",index=False)


