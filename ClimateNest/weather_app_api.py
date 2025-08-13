import tkinter as tk
import customtkinter
import weather_app_functions as wp
from PIL import Image

root = tk.Tk()
root.title('weather app')
root.geometry('1000x560')
root.configure(bg="blue violet")
root.resizable(False, False)


def combobox_1_callback(choice):
    combobox2.configure(values=wp.get_all_cities_from_company_name_in_a_list(choice))

def city_selected(choice):
    current_conditins_dict = wp.get_weather_stats(choice)
    if int(current_conditins_dict['temp_c']) <=10:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("snowy.png"),
                              size=(140, 140))
        temp_photo_label.configure(image=temp_photo)
    elif int(current_conditins_dict['temp_c']) >10 and int(current_conditins_dict['temp_c']) <=30:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("rain_photo.png"),
                              size=(140, 140))
        temp_photo_label.configure(image=temp_photo)
    else:
        temp_photo = customtkinter.CTkImage(light_image=Image.open("sunny_photo.png"),
                              size=(140, 140))
        temp_photo_label.configure(image=temp_photo)

    temp_label.configure(text=str(int(current_conditins_dict['temp_c'])) + "°C")
 


top_frame = customtkinter.CTkFrame(master=root, width=1000, height=160,border_width=3,border_color="yellow",fg_color="transparent")
top_frame.place(x=0, y=0)

middle_frame = customtkinter.CTkFrame(master=root, width=1000, height=260,border_width=3,border_color="yellow",fg_color="transparent")
middle_frame.place(x=0, y=161)

middle_left_frame = customtkinter.CTkFrame(master=middle_frame, width=250, height=260,border_width=3,border_color="yellow",fg_color="transparent")
middle_left_frame.place(x=0, y=0)


middle_temperature = customtkinter.CTkFrame(master=middle_frame, width=250, height=260,border_width=3,border_color="yellow",fg_color="transparent")
middle_temperature.place(x=251, y=0)


temp_label = customtkinter.CTkLabel(middle_temperature, text="26°C", fg_color="transparent",text_color="white",font=("Helvetica", 32, "bold"),bg_color="blue violet")
temp_label.place(x=80,y=170)


temp_photo = customtkinter.CTkImage(light_image=Image.open("sunny_photo.png"),
                              size=(140, 140))
temp_photo_label = customtkinter.CTkLabel(middle_temperature, image=temp_photo, fg_color="transparent",bg_color="transparent",text="")
temp_photo_label.place(x=90,y=40)


combobox2 = customtkinter.CTkComboBox(middle_left_frame,width=180,corner_radius=8,dropdown_fg_color="blue",border_width=2,values=['Select Country First'],
                                      command=city_selected)
combobox2.set("Select City")
combobox2.place(x=35, y=160)

combobox = customtkinter.CTkComboBox(middle_left_frame,width=180,corner_radius=8,dropdown_fg_color="blue",border_width=2,values=wp.get_all_country_names_in_a_list()
                                     ,command=combobox_1_callback)
combobox.set("Select Country")
combobox.place(x=35, y=90)




location_label = customtkinter.CTkLabel(middle_left_frame, text="Select Location", fg_color="transparent",text_color="white",width=180,font=("Helvetica", 20, "bold"),bg_color="blue violet")
location_label.place(x=35, y=40)


bottom_frame = customtkinter.CTkFrame(master=root, width=1000, height=140,border_width=3,border_color="yellow",fg_color="transparent")
bottom_frame.place(x=0, y=421)



root.mainloop()
