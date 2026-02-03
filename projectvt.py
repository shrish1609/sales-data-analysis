import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('SalesData.csv',encoding='unicode_escape',skipinitialspace=True)
print(df)
# data cleaning
print(df.head())
print(df.info())
print(df.describe())
print(df[['Age','Orders','Amount']].describe())
print(df.columns)
# # exploratry data analysis
# # analysis on gender
ax=sns.countplot(x='Gender',data=df)
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()
sales_gen=df.groupby(['Gender'],as_index=False) ['Amount'].sum().sort_values(by='Amount',ascending=False)
print(sales_gen)
sns.barplot(x='Gender',y='Amount',data=sales_gen)
plt.show()
# # result shows most of the buyers are females and their purchasing power is high

# # analysis on age(age group)
ax=sns.countplot(x='Age Group',data=df)
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()
sales_age=df.groupby(['Age Group'],as_index=False) ['Amount'].sum().sort_values(by='Amount',ascending=False)
sns.barplot(x='Age Group',y='Amount',data=sales_age)
plt.show()
# mostt buyers are of the agegroup 26-35 and are females.

# analysis on state:

sns.set(rc={'figure.figsize':(7,5)})
# # total number of orders from top 10 states
sales_state=df.groupby(['State'],as_index=False)['Orders'].sum().sort_values(by='Orders',ascending=False).head(5)
sns.barplot(x='State',y='Orders',data=sales_state)
plt.show()
# most orders are from uttarpradesh,maharashtra and karnatak

# analysis on marital status
sns.set(rc={'figure.figsize':(7,5)})
ax=sns.countplot(x='Marital_Status',data=df,hue='Gender')
for bars in ax.containers:
    ax.bar_label(bars)
plt.show()
sales_ms=df.groupby(['Marital_Status','Gender'],as_index=False) ['Amount'].sum().sort_values(by='Amount',ascending=False)
sns.barplot(x='Marital_Status',y='Amount',data=sales_ms,hue='Gender')
plt.show()
# most of the buyers are married women and have high purchasing power.

# analysis on occupation
sns.set(rc={'figure.figsize':(7,5)})
ax=sns.countplot(x='Occupation',data=df)
for bars in ax.containers:
    ax.bar_label(bars)
sales_ocp=df.groupby(['Occupation'],as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False).head(7)
sns.barplot(x='Occupation',y='Amount',data=sales_ocp)
plt.show()
# result:most buyers are working in IT sector,healthcare and then aviation.

# analysis on product category:
sns.set(rc={'figure.figsize':(14,5)})
ax=sns.countplot(x='Product_Category',data=df)
for bars in ax.containers:
    ax.bar_label(bars)
sales_pc=df.groupby(['Product_Category'],as_index=False)['Amount'].sum().sort_values(by='Amount',ascending=False).head(7)
sns.barplot(x='Product_Category',y='Amount',data=sales_pc)
plt.show()
# result: most sold products are from food,clothing and electronics.

# Analysis for top selling products:
sns.set(rc={'figure.figsize':(14,5)})
sales_pd=df.groupby(['Product_ID'],as_index=False)['Orders'].sum().sort_values(by='Orders',ascending=False).head(10)
sns.barplot(x='Product_ID',y='Orders',data=sales_pd)
plt.show()

# conclusion: married women age group 26-35 years from UP, Maharashtra and Karnatka workin in IT,Healthcare sector and Aviation are most likely to buy products from food, clothing and elctronics.
