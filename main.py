import requests
import json
import pyttsx3
engine = pyttsx3.init() # initialize the speech engine

city= input("Enter the city you are looking for: ")
apikey= "3104288103e44cbd8e7120701262804"
url=f"https://api.weatherapi.com/v1/current.json?key={apikey}&q={city}"

r=requests.get(url)
wdic = r.json()
print(wdic)
#check the json data structure: "current" -> "temp_c" and condition -> text
temp = wdic["current"]["temp_c"]
condition = wdic["current"]["condition"]["text"]
wind=wdic["current"]["wind_kph"]
humidity=wdic["current"]["humidity"]

#styling
print("-"*30)
print(f"WEATHER REPORT FOR {city.upper()}")
print("-" * 30)
print(f"Condition: {condition}")
print(f"Temperature: {temp}°C")
print(f"Wind: {wind} km/h")
print(f"Humidity: {humidity} %")
print("-" * 30)
#hello weather
#text to speech
text_to_speak = f"The current weather in {city} is {condition} with a temperature of {temp} degrees Celsius.The wind is running at :{wind} km/h and the humidity is {humidity} %"
engine.say(text_to_speak)
engine.runAndWait()