import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

root = tk.Tk()

def Toggle_ScrolledText(Text_Area, 
                        Text):
    Text_Area.configure(state='normal')
    Text_Area.insert(tk.END, 
                     Text+"\n")
    Text_Area.configure(state='disabled')

def submit_input():
    # Retrieve text from the entry widget
    user_text = input_box.get()
    Toggle_ScrolledText(text_area_1, 
                        user_text)

text_area_1 = ScrolledText(root, 
                           width=25, 
                           height=10, 
                           wrap=tk.WORD)
text_area_1.pack(padx=10, 
                 pady=10, 
                 side=tk.LEFT, 
                 fill=tk.Y, 
                 expand=True)
text_area_1.configure(state='disabled')
text_area_2 = ScrolledText(root, 
                           width=25, 
                           height=10, 
                           wrap=tk.WORD)
text_area_2.pack(padx=10, 
                 pady=10, 
                 side=tk.RIGHT, 
                 fill=tk.Y, 
                 expand=True)
text_area_2.configure(state='disabled')

input_box = tk.Entry(root)
input_box.pack()

btn = tk.Button(root, 
                text="Submit", 
                command=submit_input)
btn.pack()

root.mainloop()