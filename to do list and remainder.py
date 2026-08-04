from tkinter import *
from tkinter import messagebox
import os

FILE_NAME = "tasks.txt"

# ---------------- Functions ----------------
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for task in file:
                listbox.insert(END, task.strip())

def save_tasks():
    with open(FILE_NAME, "w") as file:
        tasks = listbox.get(0, END)
        for task in tasks:
            file.write(task + "\n")

def add_task():
    task = entry.get()
    if task != "":
        listbox.insert(END, task)
        entry.delete(0, END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Enter a task!")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Select a task!")

def clear_tasks():
    if messagebox.askyesno("Confirm", "Delete all tasks?"):
        listbox.delete(0, END)
        save_tasks()

def reminder():
    task = entry.get()
    if task != "":
        messagebox.showinfo("Reminder", f"Don't forget:\n{task}")
    else:
        messagebox.showwarning("Reminder", "Enter a task first!")

# ---------------- GUI ----------------

root = Tk()
root.title("To-Do List & Reminder")
root.geometry("400x500")

Label(root, text="To-Do List", font=("Arial", 18, "bold")).pack(pady=10)

entry = Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

Button(root, text="Add Task", width=20, command=add_task).pack(pady=5)
Button(root, text="Delete Task", width=20, command=delete_task).pack(pady=5)
Button(root, text="Reminder", width=20, command=reminder).pack(pady=5)
Button(root, text="Clear All", width=20, command=clear_tasks).pack(pady=5)

listbox = Listbox(root, width=40, height=12, font=("Arial", 12))
listbox.pack(pady=15)

load_tasks()

root.mainloop()