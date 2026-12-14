
import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title('Aceitas?')
root.geometry('600x600')
root.configure(background='#ffc8dd')


def move_button_1(event):
    if abs(event.x - button_1.winfo_x()) < 50 and abs(event.y - button_1.winfo_y()) < 40:
        x = random.randint(0, root.winfo_width() - button_1.winfo_width())
        y = random.randint(0, root.winfo_height() - button_1.winfo_height())
        button_1.place(x=x, y=y)


def accepted():
    messagebox.showinfo(
        "Meu amor",
        "Eu amo muito você, Clara. ❤️"
    )


def denied():
    button_1.destroy()


margin = tk.Canvas(
    root,
    width=500,
    bg='#ffc8dd',
    height=100,
    bd=0,
    highlightthickness=0,
    relief='ridge'
)

margin.pack()

text_id = tk.Label(
    root,
    bg='#ffc8dd',
    text='Você gosta de mim?',
    fg='#590d22',
    font=('Montserrat', 24, 'bold')
)

text_id.pack()

button_1 = tk.Button(
    root,
    text='Não',
    bg='#ffb3c1',
    relief=tk.RIDGE,
    bd=3,
    font=('Montserrat', 8, 'bold')
)

button_1.pack()

root.bind('<Motion>', move_button_1)

button_2 = tk.Button(
    root,
    text='Sim',
    bg='#ffb3c1',
    relief=tk.RIDGE,
    bd=3,
    command=accepted,
    font=('Montserrat', 14, 'bold')
)

button_2.pack()

root.mainloop()
