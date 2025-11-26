from tkinter import *

def button_clicked():
    answer = float(input.get()) * 1.609
    label_3.config(text=round(answer, 2))

window = Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

#Entry
input = Entry(width=7)
input.grid(column=1, row=0)

#Label 1
label_1 = Label(text="Miles")
label_1.grid(column=2, row=0)

#Label 2
label_2 = Label(text="is equal to")
label_2.grid(column=0, row=1)

#Label 3
label_3 = Label(text= "")
label_3.grid(column=1, row=1)

#Label 4
label_4 = Label(text="Km")
label_4.grid(column=2, row=1)

#Button
button = Button(text="Calculate", command=button_clicked)
button.grid(column=1, row=2)

window.mainloop()