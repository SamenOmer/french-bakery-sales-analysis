# French Bakery Sales Analysis 







A data analysis project based on a French bakery's daily sales data sourced from Kaggle. The dataset covers sales from 2021 to 2022 and was analyzed using Python.





###### **Dataset**



The dataset contains daily transaction records from a real French bakery, including item names, quantities sold, and sale dates.



Source: Kaggle — French Bakery Daily Sales

Period: January 2021 – September 2022

Format: CSV







###### **Key Metrics**



&#x20;              Metric                    |    Value   |

|----------------------------------------|------------|

|            Total Revenue               | €561,795.55|

|       Average Monthly Revenue          | €26,752.17 |

|       Average Daily Revenue            | €80,256.51 |

|       Avg.Croissants Sold Per Day      |   49.67    |

| Avg.Traditional Baguettes Sold Per Day |   196.67   |

&#x20;





### **Analysis:**

###### 

###### **Monthly Revenue:**



###### Insights:



Revenue followed a clear seasonal pattern across both years. Sales peaked in August and declined sharply after, pointing to strong summer demand that likely comes from increased foot traffic during the holiday season.





###### **Revenue by Weekday**

&#x20;

| Weekday | Revenue(€)|

|---------|-----------|

|  Monday | 74,415.55 |

|  Tuesday| 67,789.90 |

|Wednesday| 50,270.95 |

| Thursday| 70,640.93 |

|  Friday | 77,612.02 |

| Saturday| 94,375.32 |

| Sunday  | 126,690.88|



Insight: Sunday was the highest-earning day by a significant margin, followed by Saturday. Weekends clearly drive the most traffic, which suggests the bakery may benefit from extra staffing and stocking on those days. Wednesday was the slowest day of the week.





###### **Top 10 Best-Selling Items (by Quantity)**





Insights: The traditional baguette dominates sales by a huge margin — nearly 4x the second best-selling item. Croissants and pain au chocolat round out the top three, reflecting classic French bakery preferences.





###### **Revenue Contribution of Top 10 Items (Pie Chart)**





The traditional baguette leads with 25.9% of total revenue, confirming its role as the bakery's most important product. The "Others" category accounts for 39.3%, showing that a large portion of revenue still comes from items outside the top 10 — meaning the menu has a healthy spread rather than being overly dependent on a handful of items.





###### **Best-Selling Items by Quantity (Treemap)**



The treemap makes it easy to see how unevenly sales volume is distributed. Traditional baguettes and croissants dominate the visual space, reflecting their consistent daily demand. A small number of products account for the bulk of units sold, while most other items occupy a much smaller share.





###### **Menu Items by Revenue (Treemap)**



This treemap shifts the view from quantity to value. Some items that sell in high volumes don't necessarily generate the most revenue, while others with higher price points punch above their weight. It helps identify which products are actually driving the business financially, beyond just popularity.





###### **Forecasting (SARIMA Model)**



A SARIMA model was built to forecast future monthly revenue based on the historical data.





Method: SARIMA (Seasonal ARIMA)

Evaluation: Train-test split

RMSE: \~3,818 revenue units





The model successfully captured both the overall trend and the seasonal peaks visible in the data. The RMSE indicates reasonable accuracy given the scale of monthly revenue figures.





###### 

###### **3-Month Revenue Forecast (Oct–Dec 2022)**



The forecast suggests revenue will remain well below the August summer peak and gradually stabilize through the final quarter of 2022. This is consistent with the seasonal pattern seen in 2021, where sales dipped after summer and held steady through year-end.







###### **Tools Used**



* Python — data cleaning, analysis, and visualization
* Pandas — data manipulation
* Matplotlib / Seaborn — charts and graphs
* Statsmodels — SARIMA forecasting



