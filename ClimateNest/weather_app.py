from tkinter import *
import customtkinter
import weather_app_functions as wp
from PIL import  ImageTk, Image

root = Tk()
root.title('WEATHER FORECAST')
root.geometry('1000x560')
root.configure(bg="black")
root.resizable(False, False)

top_frame = customtkinter.CTkFrame(master=root, width=994, height=146,fg_color="dodgerblue2")
top_frame.place(x=3, y=3)

title=customtkinter.CTkLabel(top_frame, text="WEATHER APP", fg_color="transparent",text_color="white",font=("Helvetica", 60,"bold","underline"),bg_color="transparent")
title.place(x=390,y=37)

label4= customtkinter.CTkLabel(top_frame, text="......", fg_color="transparent",text_color="black",font=("Helvetica", 20),bg_color="transparent")
label4.place(x=10,y=20)

label5= customtkinter.CTkLabel(top_frame, text="Date-", fg_color="transparent",text_color="black",font=("Helvetica", 20),bg_color="transparent")
label5.place(x=10,y=55)

label6= customtkinter.CTkLabel(top_frame, text="Day-", fg_color="transparent",text_color="black",font=("Helvetica", 20),bg_color="transparent")
label6.place(x=10,y=90)

middle_input_frame = customtkinter.CTkFrame(master=root, width=245, height=257,fg_color="gray57")
middle_input_frame.place(x=3, y=152)

middle_temperature = customtkinter.CTkFrame(master=root, width=746, height=257,fg_color="gray94")
middle_temperature.place(x=251, y=152)

# image=Image.open("C:/Users/Admin/Desktop/weather/weather/64x64/day/116.png")
# new_width  = 150
# new_height = 150
# image = image.resize((new_width, new_height), Image.ANTIALIAS)
# my_img = ImageTk.PhotoImage(image)
# my_label = Label(middle_temperature,image=my_img)
# my_label.place(x=10,y=45)

temp_photo = customtkinter.CTkImage(light_image=Image.open("C:/Users/Admin/Desktop/weather/weather/64x64/day/116.png"),
                              size=(180, 180))
temp_photo_label = customtkinter.CTkLabel(middle_temperature, image=temp_photo, fg_color="transparent",bg_color="transparent",text="")
temp_photo_label.place(x=25,y=58)

label2= customtkinter.CTkLabel(middle_temperature, text="Current Weather", fg_color="transparent",text_color="black",font=("Helvetica", 35,"bold","underline"),bg_color="transparent")
label2.place(x=20,y=15)

label3= customtkinter.CTkLabel(middle_temperature, text="RealFeel - 30°C", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label3.place(x=415,y=200)

temp_label = customtkinter.CTkLabel(middle_temperature, text="26°c", fg_color="transparent",text_color="black",font=("Helvetica", 85),bg_color="transparent")
temp_label.place(x=175,y=90)

label7= customtkinter.CTkLabel(middle_temperature, text="condition - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label7.place(x=415,y=35)

label8= customtkinter.CTkLabel(middle_temperature, text="Humidity - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label8.place(x=415,y=90)

label9= customtkinter.CTkLabel(middle_temperature, text="Visibility - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label9.place(x=415,y=145)

label13= customtkinter.CTkLabel(middle_temperature, text=" - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label13.place(x=80,y=200)

# middle_last_frame = customtkinter.CTkFrame(master=root, width=248, height=257,fg_color="gray10")
# middle_last_frame.place(x=749, y=152)

bottom_frame = customtkinter.CTkFrame(master=root, width=994, height=147,fg_color="lavender")
bottom_frame.place(x=3, y=411)

label10= customtkinter.CTkLabel(bottom_frame, text="More DeDay/Nighttails:-", fg_color="transparent",text_color="black",font=("Helvetica", 30, "bold", "underline"),bg_color="transparent")
label10.place(x=30,y=15)

label11= customtkinter.CTkLabel(bottom_frame, text="Wind Speed - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label11.place(x=30,y=75)

label12= customtkinter.CTkLabel(bottom_frame, text="Wind Direction - ", fg_color="transparent",text_color="black",font=("Helvetica", 30),bg_color="transparent")
label12.place(x=340,y=75)

def combobox_1_callback(choice):
    combobox2.configure(values=wp.get_all_cities_from_company_name_in_a_list(choice))

def city_selected(choice):
    current_conditins_dict = wp.get_weather_stats(choice)
    temp_label.configure(text=str(int(current_conditins_dict['temp_c'])) + "°c")

    label3.configure(text="RealFeel - "+ str(int(current_conditins_dict['feelslike_c'])) + "°c")

    label4.configure(text=str(current_conditins_dict['city'])+", "+str(current_conditins_dict['state'])+", "+str(current_conditins_dict['country']))

    label5.configure(text="Date - "+str(current_conditins_dict['date_time']))

    label6.configure(text="Day - "+str(current_conditins_dict['day_of_week']))

    label7.configure(text="Condition - "+str(current_conditins_dict['condition']))

    label8.configure(text="Humidity - "+str(current_conditins_dict['humidity'])+"%")

    label9.configure(text="Visibility - "+str(current_conditins_dict['vis_km'])+"km")

    label11.configure(text="Wind Speed - "+str(current_conditins_dict['wind_mph'])+"mph,")

    label12.configure(text="Wind Direction - "+str(current_conditins_dict['wind_degree'])+"°/"+str(current_conditins_dict['wind_dir']))

    if int(current_conditins_dict['is_day'])==1:
        label13.configure(text="Day/Night - Day")
    else:
        label13.configure(text="Day/Night - Night")

    if int(current_conditins_dict['temp_c']) <=10:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("C:/Users/Admin/Desktop/weather/weather/64x64/night/230.png"),
                              size=(150, 150))
        temp_photo_label.configure(image=temp_photo)
        temp_photo_label.place(x=25,y=45)
    elif int(current_conditins_dict['temp_c']) >10 and int(current_conditins_dict['temp_c']) <=20:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("C:/Users/Admin/Desktop/308.png"),
                              size=(150, 150))
        temp_photo_label.configure(image=temp_photo)
        temp_photo_label.place(x=25,y=45)
    elif int(current_conditins_dict['temp_c']) >20 and int(current_conditins_dict['temp_c']) <=30:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("C:/Users/Admin/Desktop/179.png"),
                              size=(150, 150))
        temp_photo_label.configure(image=temp_photo) 
        temp_photo_label.place(x=25,y=50)   
    else:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("C:/Users/Admin/Desktop/113.png"),
                              size=(150, 150))
        temp_photo_label.configure(image=temp_photo)
        temp_photo_label.place(x=25,y=58)

combobox2 = customtkinter.CTkComboBox(middle_input_frame,width=170,height=40,corner_radius=8,dropdown_fg_color="white",border_width=2,values=['Select Country First'],
                                      command=city_selected)
combobox2.set("Select City")
combobox2.place(x=35, y=160)

combobox = customtkinter.CTkComboBox(middle_input_frame,width=170,height=40,corner_radius=8,dropdown_fg_color="white",border_width=2,values=wp.get_all_country_names_in_a_list()
                                     ,command=combobox_1_callback)
combobox.set("Select Country")
combobox.place(x=35, y=90)

location_label = customtkinter.CTkLabel(middle_input_frame, text="Select Location", fg_color="transparent",text_color="black",width=170,font=("Helvetica", 30, "bold"),bg_color="transparent")
location_label.place(x=11, y=30)

city_selected("gandhinagar")
root.mainloop()