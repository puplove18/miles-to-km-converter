import tkinter as tk
from tkinter import ttk
import ttkbootstrap as ttk


def convert():
    mile_input = entry_Int.get()
    km_output = mile_input * 1.61
    output_string.set (km_output)


# window
window = ttk.Window(themename = "darkly")
window.title("Miles to kilometers converter")
window.geometry("800x400")

# title
title_label = ttk.Label(
    master = window, 
    text = "Miles to kilometers converter", 
    font = 'Calibri 20 bold'
    )
title_label.pack(pady = 10)

# explanation
explanation_label = ttk.Label(
    master = window, 
    text = "Enter the value in miles below to get the value in kilometers.\n it only takes integers as input.", 
    font = 'Calibri 10'
    )
explanation_label.pack(pady = 5)

# input field
input_frame = ttk.Frame(master = window)
entry_Int = tk.IntVar()
entry = ttk.Entry(
    master = input_frame, 
    textvariable = entry_Int
    )
button = ttk.Button(
    master = input_frame, 
    text = "Convert", 
    command = convert
    )
entry.pack(side = "left", padx = 10)
button.pack(side = "left")
input_frame.pack(pady = 20)

# output
output_string = tk.StringVar()
output_label = ttk.Label(
    master = window, 
    text = "Output", 
    font = 'Calibri 24',
    textvariable = output_string
    )
output_label.pack(pady = 5)

# run
window.mainloop()

 