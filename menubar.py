from tkinter import *
screen = Tk()

screen.title('basics')
screen.geometry('500x500', )
screen.config(background='red',)

menubar = Menu(screen, activebackground = 'yellow')

file = Menu(menubar, tearoff= 1, relief= 'sunken', background= 'green')

menubar.add_cascade(label= 'FILE', menu = file)
file.add_command(label= 'New', command= 'None')
file.add_separator()
file.add_command(label= 'Exit', command= screen.destroy)
file.add_command(label='Close Tab', command= screen.destroy)
file.add_command(label='Save', command='None')
file.add_separator()
file.add_command(label='Save As',command='None')
file.add_command(label='Open Folder',command='None')

edit = Menu(menubar, tearoff=0)

menubar.add_cascade(label='EDIT', menu=edit)
edit.add_command(label='Undo', command=None)
edit.add_command(label='Redo', command=None)
edit.add_separator()
edit.add_command(label='Cut', command=None)
edit.add_command(label='Copy', command=None)
edit.add_command(label='Paste', command=None)
edit.add_command(label='Select All', command=None)

view = Menu(menubar, tearoff=0)

menubar.add_cascade(label='View', menu=edit)
view.add_command(label='Search', command=None)
view.add_command(label='Source Control', command=None)
view.add_command(label='Run', command=None)
view.add_command(label='Extensions', command=None)
view.add_separator()
view.add_command(label='Chat', command=None)


screen.config(menu =  menubar)

spinbox = Spinbox(screen, from_ = 0, to = 20, buttonbackground= 'blue', state= 'readonly')
spinbox.pack(side = 'top', pady= 20) 


screen.mainloop()