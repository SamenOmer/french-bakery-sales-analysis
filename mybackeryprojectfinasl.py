import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\Users\LENOVO\Desktop\python basics\python files\projects\Bakery sales.csv")
print(df.head())
print(df.info())

#cleaning data

df["date"]=pd.to_datetime(df["date"])
print(df.info())
df["time"]=pd.to_datetime(df["time"],format="%H:%M").dt.time
df = df.drop(columns='Unnamed: 0')

df["Quantity"]=df["Quantity"].astype(int)
print(df.head())
print(df.info())
df["unit_price"]=df["unit_price"].str.replace("€","",regex=False).str.replace(",",".",regex=False).astype(float)
df["article"]=df["article"].str.strip().str.lower()
print(df["article"].unique())
df["article"]=df["article"].str.strip().str.lower()
df["article"]=df["article"].str.replace("12 macaron","macaron")
print(df["article"].unique())
df["ticket_number"]=df["ticket_number"].astype(int)
print(df.info())
print(df.duplicated().sum())
df=df.drop_duplicates()
print(df.shape)
df=df[(df["Quantity"]>0) & (df["unit_price"]>0)]

#revenue calculation 
revenue=(df["Quantity"]*df["unit_price"]).sum()
print("Revenue=€",revenue)
print(df["date"].min())
print(df["date"].max())
df["revenue"]=df["Quantity"]*df["unit_price"]

#monthly revenue calculation
df["year"]=df["date"].dt.year
df["weekday"]=df["date"].dt.weekday
df["month"]=df["date"].dt.to_period("M")
df["weekday"]=df["weekday"].map(
    {0:"Monday",1:"Tuesday",2:"Wednesday",3:"Thursday",4:"Friday",5:"Saturday",6:"Sunday"}
)
print(df.head())

#monthyl revenue plot
monthly_revenue=df["revenue"].groupby(df["month"]).sum()
print(monthly_revenue)
print(monthly_revenue.index)
plt.figure(figsize=(16,6))
plt.plot(monthly_revenue.index.astype(str), monthly_revenue.values,marker="o")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

 #Discussion:
# Revenue exhibited a clear seasonal pattern over the analysis period.
# Sales reached their highest levels during August in both 2021 and 2022,
# indicating increased customer demand during the summer months.
# Revenue declined after August, suggesting that sales are influenced
# by seasonal factors.

#weekday revenue plot

weekday_revenue=df["revenue"].groupby(df["weekday"]).sum()
color=["red","orange","yellow","blue","lightgreen","pink","purple"]
weekday_order=["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
weekday_revenue=weekday_revenue.reindex(weekday_order)
plt.bar(weekday_revenue.index,weekday_revenue.values,color=color)

plt.xlabel("Weekday")
plt.ylabel("Revenue")
plt.title("Revenue vs Weekday")
plt.tight_layout()
plt.show()
print(weekday_revenue)

#Discussion:
# Revenue varied significantly across weekdays.
# Weekend days generated the highest revenue, with Sunday being the
# strongest performing day. This indicates higher customer traffic
# during weekends and may require additional staffing and inventory.



#top 10 best selling item on basis of quantity
top10=df["Quantity"].groupby(df["article"]).sum().sort_values(ascending=False).head(10)
print(top10)

#Contribution of Top 10 Bakery Items to Total Revenue
top_10 = df.groupby("article")["revenue"].sum().sort_values(ascending=False).head(10)
others = df["revenue"].sum() - top_10.sum()
pie_data = pd.concat([top_10, pd.Series([others], index=["Others"])])
plt.pie(pie_data, labels=pie_data.index, autopct="%1.1f%%")
plt.title("Contribution of Top 10 Bakery Items to Total Revenue")
plt.show()

# Discussion:
#The pie chart illustrates the contribution of the top 10 bakery items to total revenue. The "Others" category accounts for 39.3% of total revenue, indicating that a substantial portion of sales comes from products outside the top 10 items. Among the top-performing products, Traditional Baguette contributes the largest share, accounting for 25.9% of total revenue. This highlights the importance of Traditional Baguette as a key revenue-generating product for the bakery.


#tree map for best selling items

import plotly.express as px
fig=px.treemap(
    df,
    path=[px.Constant("<b> Menu items"),"article"],
    values="Quantity",
    title="best selling Menu items"
   )
fig.data[0].textinfo="label+text+value"

fig.show()

#Discussion:
# The treemap highlights the relative sales volume of each menu item.
# Larger sections represent products with higher quantities sold.
# Croissants and traditional baguettes occupied the largest areas,
# indicating strong customer demand and consistent popularity.
# The visualization shows that a small number of products account for
# a significant share of total units sold.




#item based on revenue 
fig=px.treemap(df,
               path=[px.Constant("<b> Menu items"),"article"],
               values="revenue",
               title="top Menu items based on revenue")
fig.data[0].textinfo="label+text+value"
fig.show()


# Discussion:
# The revenue-based treemap illustrates the contribution of each menu
# item to total bakery revenue. While some products sold in large
# quantities, other products generated substantial revenue due to their
# higher selling prices. The visualization reveals which products are
# most valuable from a revenue perspective and helps identify key
# products that drive overall business performance.

#forcating monthyl revenue
from statsmodels.tsa.statespace.sarimax import SARIMAX

train=monthly_revenue[:-3]
test=monthly_revenue[-3:]

model=SARIMAX(train,order=(1,1,1),seasonal_order=(1,1,1,12))
model_fit=model.fit()

predictions = model_fit.forecast(steps=3)
print(predictions)

from sklearn.metrics import mean_squared_error
import numpy as np

rmse=round(np.sqrt(mean_squared_error(test,predictions)),2)
print("RMSE:", rmse)

print(monthly_revenue.mean())
#ploting actual vs predicted value
train.index = train.index.to_timestamp()
test.index = test.index.to_timestamp()
predictions.index = predictions.index.to_timestamp()
plt.figure(figsize=(12,6))
plt.plot(train.index, train, label='Train')
plt.plot(test.index, test, label='Actual')
plt.plot(predictions.index, predictions,label='Forecast', linestyle='--')

plt.title("Monthly Revenue Forecast")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.savefig("monthyly.png")

plt.show()

# Discussion:
# A SARIMA model was used to forecast future monthly revenue.
# The model was evaluated using a train-test split and achieved an
# RMSE of approximately 3818 revenue units. The forecast successfully
# captured the overall trend and seasonal movement in the data.

#final forcasting for 3 months

final_model=SARIMAX(monthly_revenue,
                    order=(1,1,1),
                    seasonal_order=(1,1,1,12))
final_result=final_model.fit()
results=final_result.forecast(3)

monthly_revenue.index=monthly_revenue.index.to_timestamp()
results.index=results.index.to_timestamp()
plt.plot(monthly_revenue.index,monthly_revenue.values,label="actual revenue")
plt.plot(results.index,results.values,label="predicted value")
plt.legend()
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.show()
#Discussion:
# Forecast results suggest that revenue will remain below the summer
# peak observed in August. Revenue is expected to stabilize during the
# final quarter of 2022, providing useful information for inventory,
# staffing, and operational planning.

#some important info 
avg_mon_revenue=monthly_revenue.mean()
print("average monthly revenue=",avg_mon_revenue)

avg_day_revenue=weekday_revenue.mean()
print("average day revenue=",avg_day_revenue)
#determing averge no ofcroosoants nad tradition bagette sold daily

num_days=df["date"].nunique()
total_cros=df.loc[df["article"]=="croissant","Quantity"].sum()
 

avg_cros=total_cros/num_days

total_baguette=df.loc[df["article"]=="traditional baguette","Quantity"].sum()

avg_bag=total_baguette/num_days

print("avaerge no of crooissants sold daily=",round(avg_cros,2))
print("average no of traditional baguette sold daily=",round(avg_bag,2))


 #CONCLUSION
# ==================================================

# The analysis identified seasonal sales patterns, key revenue drivers,
# and customer purchasing behavior within the bakery. Croissants and
# traditional baguettes emerged as important products, while weekend
# sales generated the highest revenue. The forecasting model provided
# reasonable estimates of future revenue and demonstrated how historical
# sales data can support business decision-making.