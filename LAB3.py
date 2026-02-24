
from tkinter import *
from tkinter import messagebox
main=Tk()

main.title("My App")
main.geometry("300x400")
main.configure(bg="gray")


def addT():
    mydata=task.get()
    if mydata:
       myList.insert(END,mydata)
       task.delete(0,END)
    else:
        messagebox.showerror("ERROR","Please Enter Task")

def clearT():
    myList.delete(0,END)

def removeT():
    try:
        selected= myList.curselection()[0]
        myList.delete(selected)
    except IndexError:
        messagebox.showerror("ERROR","please select a task befere deleting")

def doneT():
    selected= myList.curselection()[0]
    mytask=myList.get(selected)
    myList.delete(selected)
    myList.insert(selected,mytask + " ✓")

task= Entry(main,width=40,bd=2,relief="flat")
task.pack(pady=10)

addTask= Button(main,text="Add Task",command=addT,bg="blue")
addTask.pack(pady=10)

myList=Listbox(main,width=40)
myList.pack()

done=Button(main,text="Mark as Done",command=doneT,bg="red")
done.pack()

remove=Button(main,text="Remove Task", command=removeT,bg="green")
remove.pack()

clear=Button(main,text="Clear All Tasks", command=clearT,bg="yellow")
clear.pack()


main.mainloop()