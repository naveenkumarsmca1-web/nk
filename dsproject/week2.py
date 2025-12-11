import pandas as pd 
import matplotlib.pyplot as mp 
weather=pd.read_csv("bangaloredata.csv") 
print(weather.isnull()) 
print(weather.notnull()) 
print(weather.dropna(axis=0,how='all')) 
#HANDLING THE MISSING DATA: 
print(weather.isnull().sum()) 
weather['tavg']=weather['tavg'].fillna(weather['tavg'].mean()) 
weather['tmin']=weather['tmin'].fillna(weather['tmin'].mean()) 
weather['tmax']=weather['tmax'].fillna(weather['tmax'].mean()) 
weather['prcp']=weather['prcp'].fillna(weather['prcp'].mean()) 
print(weather.isnull().sum()) 
#DATA PROCESSING: 
weather['time']=pd.to_datetime(weather['time'],format="%d-%m-%Y") 
weather['year']=weather['time'].dt.year 
weather['month']=weather['time'].dt.month 
weather['date']=weather['time'].dt.date 
print(weather) 
#CALCULATE YEARLY AVERAGES 
yearly=weather.groupby("year")["tavg"].mean().reset_index() 
print(yearly) 
#VISUALIZE YEARLY AVERAGE TEMPERATURE 
mp.figure(figsize=(10,5)) 
mp.plot(yearly["year"],yearly["tavg"],marker='o',color='blue',linestyle='-') 
mp.title("Average Annual Temperature(1990-2022)") 
mp.xlabel("Year") 
mp.ylabel("Average Temperature") 
mp.show() 
