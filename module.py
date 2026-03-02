import sys
import os
import requests
from datetime import datetime,timezone,timedelta
from dotenv import load_dotenv

load_dotenv("secApi.env")

API_KEY = os.getenv("API_KEY")
BASED_URL = "http://api.openweathermap.org/data/2.5/weather"

def chooseCities():
    
    cities = ["Tokyo","Seoul","Hong Kong","New York"]
    print(" ")
    print("List of cities")
    print("==============")
    for num in enumerate(cities,start=1):
        i = num[0]
        cityList = num[1]
        print(f"{i}.{cityList}")
        x = len(cities) + 1
    option = input(f"{x}.Enter the index of the cities or the name: ")
    
    if option == "1":
        city = cities[0]
    elif option == "2":
        city = cities[1]
    elif option == "3":
        city =cities[2]
    elif option == "4":
        city == cities[3]
    else:
        city = option
    os.system('cls')
    
    fetchingData(city)
    
    
def fetchingData(city):
    
    params = {
        "q" : city,
        "appid" : API_KEY,
        "units" : "metric"
        }
    response = requests.get(BASED_URL,params=params)
    data = response.json()
    
    timediff = data["timezone"]
    offset = timedelta(seconds=timediff)
    riseLocal = datetime.fromtimestamp(data["sys"]["sunrise"],tz=timezone.utc) + offset
    setLocal = datetime.fromtimestamp(data["sys"]["sunset"],tz=timezone.utc) + offset
    timeLocal = datetime.fromtimestamp(data["dt"],tz=timezone.utc) + offset
    
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    feels = data["main"]["feels_like"]
    desc = data["weather"][0]["description"]
    sunrise = riseLocal.strftime("%H:%M")
    sunset = setLocal.strftime("%H:%M")
    time = timeLocal.strftime("%d-%m-%y %H:%M")
    
    print(f"🌤 Weather in {city} as of {time}")
    print(f"Temperature: {temp}°C")
    print(f"Feels like: {feels}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {desc}")
    print(f"Sunrise on: {sunrise}")
    print(f"Sunset on: {sunset}")
    
    os.system('pause')
    os.system('cls')
    
    
def CurrentLocation():
    
    #fetching our locatuon based on IP Address
    geo = requests.get("http://ip-api.com/json/").json()
    city = geo["city"]
    country = geo["country"]
    print(" ")
    print(f"Detected location: {city},{country}")    
    os.system('cls')
    
    fetchingData(city)

def exit ():
    sys.exit(0)