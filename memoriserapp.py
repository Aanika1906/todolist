from tkinter import *
from tkinter import messagebox
window=Tk()#creates window
window.geometry("500x500")#the measureemnts of the window
window.title("to do list:)")
window.config(background="yellow")

def addition():
    task=itementry.get()
    listboxone.insert(END,task)
    itementry.delete(0,END)
    messagebox.showinfo("SUCCESFULLY DONE","Your item has been added")

def deletion():
    selectedbox=listboxone.curselection()
    for i in selectedbox:
        listboxone.delete(i)

def saving():
    

heading=Label(window,text="TO DO LIST",font=("Arial",20),background="yellow",foreground="blue")
heading.place(x=120,y=40)
itementry=Entry(window,width=25,foreground="blue")
itementry.place(x=100,y=100)
listboxone=Listbox(window,width=50,height=20)
listboxone.place(x=90,y=150)

add_button=Button(window,text="ADD",command=addition)
add_button.place(x=250,y=100)
delete_button=Button(window,text="DELETE",command=deletion)
delete_button.place(x=300,y=100)
open_button=Button(window,text="OPEN",command=None)
open_button.place(x=360,y=100)
save_button=Button(window,text="SAVE",command=None)
save_button.place(x=420,y=100)



window.mainloop()