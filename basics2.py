from tkinter import *
from tkinter.ttk import *

screen = Tk()

screen.title('basics')
screen.geometry('500x500', )
screen.config(background='red')
def go():
    print('hello')
    button.config(default= 'disabled')
    while progress_bar['value'] < 100:
        progress_bar['value'] += 0.1


progress_bar = Progressbar(screen, length= 200, mode='determinate',orient= VERTICAL, cursor= "hand1")


progress_bar.pack(side= 'left', anchor= 'nw')
def go():
    print('hello')
    while progress_bar['value'] < 100:
        progress_bar['value'] += 1

button = Button(screen,text = 'go', name= 'gobutton', command= go)
button.pack(side= 'left', anchor = 'sw')


screen.mainloop()