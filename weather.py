import requests
import pytest

def get_weather(city):
    #This service does not exist yet, how do we test it?
    response = requests.get(f"https://api.example.com/weather?city={city}")
    data = response.json()
    return data["temperature"]