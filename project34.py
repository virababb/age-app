#import necessary functions
from tkinter import *
import math


root = Tk()

root.title("Age Calculator App")

root.geometry("400x400")



lbl = Label(text= "This application lets you calculate an age.", fg="white", bg="#072F5F", height=1, width=300)



name_lbl = Label(text= "Name", bg="#3895D3")
date_lbl = Label(text= "Date", bg="#D33838")
month_lbl = Label(text= "Month", bg="#3895D3")
year_lbl = Label(text= "Year", bg="#D33838")

name_entry = Entry()
date_entry = Entry()
month_entry = Entry()
year_entry = Entry()


def display():

    name = (name_entry.get())
    date = int(date_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())

    global message
    message = " Your age is at the beginning "+name



    step1 = 2026 - year
    step2 = 12 - month
    step3 = 21- date


    if step2 > 6:
           age = step1
    else:
          age = step1 -1

    text_box.insert(END, age)
    text_box.insert(END, message)

text_box = Text(height=3)

btn = Button(text="Find out age", command=display, height=1, bg = "#1261A0", fg = "white")

lbl.pack()
name_lbl.pack()
date_lbl.pack()
month_lbl.pack()
year_lbl.pack()

name_entry.pack()
date_entry.pack()
month_entry.pack()
year_entry.pack()

btn.pack()
text_box.pack()

root.mainloop()

