## WEIGHT CONVERSION PROJECT ##

from tkinter import *
from tkinter import messagebox

window=Tk()
window.title("Option Menu Example")
window.geometry("1600x900")
unit=StringVar()
units=["Pounds to Kilograms", "Kilograms to Pounds", "Kilograms to Ounces", "Ounces to Kilograms"]
unit.set(units[0])

def show():
    print(country.get())

def convert():
    weight=e1.get().strip()
    choice=unit.get()
    if weight=="":
        messagebox.showerror("Error", "Please enter a valid weight!")
        return

    try:
        weight=float(weight)
    except ValueError:
        messagebox.showerror("Errow", "Please enter a valid weight!")
        return

    # CONVERSION #

    if choice=="Pounds to Kilograms":
        result=weight/2.20462
        resulttext.set(f"{weight} Pounds is equal to {result} Kilograms")

    elif choice=="Kilograms to Pounds":
        result=weight*2.20462
        resulttext.set(f"{weight} Kilograms is equal to {result} Pounds")

    elif choice=="Kilograms to Ounces":
        result=weight*35.274
        resulttext.set(f"{weight} Kilograms is equal to {result} Ounces")

    elif choice=="Ounces to Kilograms":
        result=weight/35.274
        resulttext.set(f"{weight} Ounces is equal to {result} Kilograms")

def clear():
    e1.delete(0, END)
    unit.set(units[0])
    resulttext.set("")

# OPTION MENU #
Label(window, text="Please Enter the Weight").pack()

e1=Entry(window, justify="center")
e1.pack()

option=OptionMenu(window, unit, *units)
option.config(width=35)
option.pack()

Button(window, text="CONVERT", command=convert).pack()
Button(window, text="CLEAR", command=clear).pack()
resulttext=StringVar()
Label(window, textvariable=resulttext, font=("Times New Roman", 14)).pack()

window.mainloop()
