import requests
import json
import customtkinter
import tkinter as tk
from PIL import  ImageTk, Image
from datetime import datetime


def get_all_country_names_in_a_list():
    url = "https://countriesnow.space/api/v0.1/countries"
    global my_new_dict
    my_new_dict = {}
    response = requests.request("GET", url)
    response
    country_city_dict = json.loads(response.text)
    country_city_dict = country_city_dict['data']
    for i in country_city_dict:
        country =  i['country']
        list_city = i['cities']
        my_new_dict[country]=list_city
    return sorted(list(my_new_dict))


def get_all_cities_from_company_name_in_a_list(country_name):
    cities_list = my_new_dict[country_name]
    return sorted(cities_list)

def get_weather_stats(city):
    final_dict = {}
    weather_url =f'http://api.weatherapi.com/v1/current.json?key=8d32e5c815db47e9b8293050232608&q={city}&q=bulk'
    time_url = 'https://api.api-ninjas.com/v1/worldtime?city={}'.format(city)
    time_response = requests.get(time_url, headers={'X-Api-Key': 'RuhzI5te9j1Ee4QD4MdF/Q==iJmGEqLeAX6SjogG'})
    time_dict = json.loads(time_response.text)
    weather_response = requests.request("GET", weather_url)
    weather_dict = json.loads(weather_response.text)
    weather_location = weather_dict['location']
    weather_dict = weather_dict['current']
    final_dict['city']=weather_location['name']
    final_dict["state"]=weather_location['region']
    final_dict["country"]=weather_location['country']
    final_dict["date_time"]=weather_location['localtime']
    # final_dict['date']=time_dict['date']
    # final_dict['datetime']=time_dict['datetime']
    final_dict['day_of_week']=time_dict['day_of_week']
    final_dict['temp_c']=weather_dict['temp_c']
    final_dict['temp_f']=weather_dict['temp_f']
    final_dict['is_day']=weather_dict['is_day']
    final_dict['condition']=weather_dict['condition']['text']
    final_dict["icon"]=weather_dict['condition']['icon']
    final_dict['humidity']=weather_dict['humidity']
    final_dict['vis_km']=weather_dict['vis_km']
    final_dict['wind_mph']=weather_dict['wind_mph']
    final_dict['feelslike_c']=weather_dict['feelslike_c']
    final_dict['wind_degree']=weather_dict['wind_degree']
    final_dict['wind_dir']=weather_dict['wind_dir']
    final_dict['pressure_in']=weather_dict['pressure_in']
    final_dict['gust_speed']=weather_dict['gust_kph']
    final_dict['uv']=weather_dict['uv']
    return final_dict


