#!/usr/bin/env python
# coding: utf-8

# In[4]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# In[5]:


data=pd.read_csv("C:/Users/savir/Downloads/airlines_flights_data.csv")
print(data)


# In[6]:


#Data Cleanig
data.drop( columns="index", inplace=True)
data





















# In[7]:


data.head(10)


# In[8]:


data.tail(11)


# In[9]:


data.info()


# In[10]:


data.describe()


# In[11]:


data.isnull().sum()


# In[12]:


data[data.duplicated()]


# In[13]:


import sqlite3


# In[14]:


#-- 1.  Find the average ticket price per airline. 


# In[15]:


data.groupby("airline")["price"].mean().reset_index()


# In[16]:


#-- 2. List the top 5 most expensive routes (source to destination). 
data["route"]=data["source_city"]+ "--" +data["destination_city"]
data.groupby("route", observed=False)["price"].mean().sort_values(ascending=False).head(5).reset_index()


# In[17]:


#-- 3. Which airline offers the lowest average ticket price for Business class?
data1= data[data["class"] == "Business"]
data1.groupby("airline")["price"].mean().sort_values(ascending=True).reset_index()


# In[18]:


#-- 4. Find routes with more than 50 flights and their average ticket prices. 
routes=(data.groupby("route").agg(flights=("route", "count"),avg_price=("price", "mean") ).reset_index())
popular_routes = routes[routes["flights"] > 50]

print(popular_routes)


# In[19]:


#-- 5. Compare average price difference between Economy and Business class per airline.
plt.figure(figsize=(8,6))
sns.boxplot(data=data, x="class", y="price")
plt.title("Price Distribution by Class (Economy vs Business)", fontsize=14 ,weight="bold")
plt.xlabel("Class", fontsize=14 ,weight="bold")
plt.ylabel("Price", fontsize=14 ,weight="bold")
plt.grid(True)
plt.show()


# In[20]:


sns.lineplot(data=data,x='class',y='price')


# In[21]:


#-- 6. Which cities have the most incoming flights? 
flights=data.groupby('destination_city')['airline'].count().reset_index()
print(flights)


# In[22]:


#-- 7. Which cities have the most outgoing flights?  
flights=data.groupby('source_city')['airline'].count().reset_index()
print(flights)


# In[23]:


#-- 8. Find the busiest route (most number of flights). 
data.groupby("route")["airline"].count().reset_index()


# In[24]:


busiest_route = (
    data.groupby("route")["airline"]
        .count()
        .reset_index(name="num_flights")
        .sort_values(by="num_flights", ascending=False)
        .head(10)
)

print(busiest_route)


# In[25]:


#-- 9. List the top 3 airlines with cheapest average prices for each route.


avg_prices = (data.groupby(["route", "airline"])["price"].mean().reset_index())


avg_prices = avg_prices.sort_values(by=["route", "price"], ascending=[True, True])


cheapest = avg_prices.groupby("route").head(3).reset_index(drop=True)

(cheapest).head(3)


# In[26]:


#-- 10. Find flights with duration more than 5 hours but priced below average. 

avg_price = data["price"].mean()

data[(data["duration"] > 5) & (data["price"] < avg_price)].head(15)


# In[27]:


#-- 11. Which flight class shows the highest average price variation (std deviation)?  
variation=data.groupby("class")["price"].std().reset_index(name="price_std")
highest_variation = variation.sort_values(by="price_std", ascending=False).head(5)

print(highest_variation)


# In[28]:


#-- 12. Find how ticket prices vary with number of days left before departure.
data.groupby("days_left")["price"].mean().sort_values().plot(kind="line")
plt.title("ticket prices vary with number of days left before departure",fontsize=12,weight="bold")
plt.xlabel("days_left",fontsize=10, weight="bold")
plt.ylabel("price")
plt.show()


# In[29]:


data.groupby("days_left")["price"].mean().sort_values().plot(kind="bar")
plt.title("ticket prices vary with number of days left before departure",fontsize=12,weight="bold")
plt.xlabel("days_left",fontsize=10, weight="bold")
plt.ylabel("price",fontsize=10, weight="bold")
plt.grid(True)
plt.show()


# In[30]:


#-- 13. Which time of day (Morning, Evening, etc.) has the highest average ticket price? 
time=data.groupby("departure_time")["price"].mean().sort_values(ascending=False)
(time).head(3)
time.plot.bar()
plt.title("departure_time has the highest average ticket price")
plt.xlabel("avg ticket price")
plt.ylabel("departure_time")
plt.show()



# In[31]:


#-- 14. Find Price trends by airline and travel class 
trend=data.groupby(["airline", "class"])["price"].mean().reset_index()
print(trend.head())
pivot = trend.pivot(index="airline", columns="class", values="price")

# Plot grouped bar chart
pivot.plot(kind="bar", figsize=(12,6))
plt.title("Price Trends by Airline and Travel Class")
plt.xlabel("Airline")
plt.ylabel("Average Ticket Price")
plt.show()




# In[33]:


#-- 15. Compare the airlines average prices for non-stop vs. 1-stop vs. 2+ stops flights

df = data.groupby(["airline", "stops"])["price"].mean().reset_index()
pivot = df.pivot(index="airline", columns="stops", values="price")
pivot.plot(kind="bar", figsize=(12,6))
plt.title("Average Ticket Price by Airline and Stops")
plt.xlabel("Airline")
plt.ylabel("Average Ticket Price")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.show()


# In[ ]:




