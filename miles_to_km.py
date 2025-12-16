from tkinter import *

def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.689
    result_label.config(text=f"{km}")

window = Tk()
window.title("Miles to km calculator")
window.minsize(width= 250, height = 150)
window.config( padx= 20, pady = 20)


miles_input = Entry(width = 20)
miles_input.grid(column=1, row =0)

miles_label =  Label(text ="miles")
miles_label.grid(column=2, row =0)

is_equal_to_label = Label(text ="equal to")
is_equal_to_label.grid(column=0, row =1)

km_label = Label(text ="km")
km_label.grid(column=2, row =1)

calculate_button = Button(text ="Calculate", bg="red", fg="white", command = miles_to_km)
calculate_button.grid(column=1, row =2)

result_label = Label(text = "0" )
result_label.grid(column=1, row =1)

window.mainloop()