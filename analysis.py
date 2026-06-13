import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

from bokeh.plotting import figure, show
from bokeh.io import output_file

import plotly.express as px

# Read Dataset
df = pd.read_csv(r"C:\Users\vigne\OneDrive\Documents\Desktop\hypertechinfo intern\Car_Sales_Analysis\car_sales.csv")

# Dataset Information
print(df.head())
print(df.info())
print(df.describe())

# Data Cleaning
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)

# Revenue Column
df["Revenue"] = df["Price"] * df["Units_Sold"]
sales = df.groupby("Car_Model")["Units_Sold"].sum()

plt.figure(figsize=(8,5))
sales.plot(kind="bar")
plt.title("Units Sold by Car Model")
plt.ylabel("Units Sold")
plt.show()

region_sales = df.groupby("Region")["Units_Sold"].sum()

plt.figure(figsize=(6,6))
plt.pie(region_sales,
        labels=region_sales.index,
        autopct="%1.1f%%")

plt.title("Regional Sales Distribution")
plt.show()
sns.countplot(x="Region", data=df)
plt.title("Number of Records per Region")
plt.show()
sns.scatterplot(
    x="Price",
    y="Units_Sold",
    hue="Region",
    data=df
)

plt.title("Price vs Units Sold")
plt.show()
fig = px.bar(
    df,
    x="Car_Model",
    y="Units_Sold",
    color="Region",
    title="Car Sales by Model"
)

fig.show()
fig = px.line(
    df,
    x="Year",
    y="Revenue",
    color="Car_Model",
    title="Revenue Trend"
)

fig.show()
output_file("bokeh_bar.html")

p = figure(
    x_range=list(df["Car_Model"]),
    title="Units Sold"
)

p.vbar(
    x=df["Car_Model"],
    top=df["Units_Sold"],
    width=0.5
)

show(p)
output_file("bokeh_line.html")

p = figure(title="Revenue Analysis")

p.line(
    x=np.arange(len(df)),
    y=df["Revenue"],
    line_width=2
)

show(p)