
# TO-DO LIST APPLICATION
# CODTECH TASK 2

import tkinter as tk
from tkinter import messagebox

# Main Window
root = tk.Tk()
root.title("To-Do List Application")
root.geometry("450x500")
root.configure(bg="#E8EAF6")

# Heading
heading = tk.Label(
    root,
    text="MY TO-DO LIST",
    font=("Arial", 22, "bold"),
    bg="#E8EAF6",
    fg="#303F9F"
)
heading.pack(pady=20)

# Entry Box
task_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=25,
    bd=2
)
task_entry.pack(pady=10)


# Add Task Function
def add_task():
    task = task_entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Please enter a task!")
    else:
        task_list.insert(tk.END, task)
        task_entry.delete(0, tk.END)


# Delete Task Function
def delete_task():
    selected = task_list.curselection()

    if selected:
        task_list.delete(selected[0])
    else:
        messagebox.showwarning(
            "Warning", "Please select a task!"
        )


# Complete Task Function
def complete_task():
    selected = task_list.curselection()

    if selected:
        task = task_list.get(selected[0])
        task_list.delete(selected[0])
        task_list.insert(tk.END, "✔ " + task)
    else:
        messagebox.showwarning(
            "Warning", "Please select a task!"
        )


# Clear All Tasks Function
def clear_tasks():
    if messagebox.askyesno(
        "Confirm", "Do you want to clear all tasks?"
    ):
        task_list.delete(0, tk.END)


# Task List
task_list = tk.Listbox(
    root,
    font=("Arial", 13),
    width=35,
    height=12,
    bg="white",
    fg="black",
    selectbackground="#7986CB"
)
task_list.pack(pady=15)


# Buttons
add_button = tk.Button(
    root,
    text="Add Task",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15,
    command=add_task
)
add_button.pack(pady=5)

complete_button = tk.Button(
    root,
    text="Complete Task",
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    width=15,
    command=complete_task
)
complete_button.pack(pady=5)

delete_button = tk.Button(
    root,
    text="Delete Task",
    font=("Arial", 12, "bold"),
    bg="#F44336",
    fg="white",
    width=15,
    command=delete_task
)
delete_button.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear All",
    font=("Arial", 12, "bold"),
    bg="#FF9800",
    fg="white",
    width=15,
    command=clear_tasks
)
clear_button.pack(pady=5)

# Run Application
root.mainloop()
