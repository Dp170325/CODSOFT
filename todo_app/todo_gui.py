import tkinter as tk
from tkinter import messagebox

# -------- FUNCTIONALITY --------
def add_task():
    task = entry.get()
    if task.strip() != "":
        task_listbox.insert(tk.END, "• " + task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Empty Task", "Please type something!")

def delete_task():
    try:
        index = task_listbox.curselection()[0]
        task_listbox.delete(index)
    except IndexError:
        messagebox.showwarning("No Selection", "Select a task to delete!")

def mark_done():
    try:
        index = task_listbox.curselection()[0]
        task = task_listbox.get(index)
        if not task.startswith("✔ "):  # Prevent double check
            task_listbox.delete(index)
            task_listbox.insert(index, "✔ " + task)
    except IndexError:
        messagebox.showwarning("No Selection", "Select a task to mark done!")

# -------- MAIN WINDOW --------
window = tk.Tk()
window.title("Cute To-Do App 🌸")
window.geometry("450x600")
window.configure(bg="#FDF7FF")  # Soft pastel background

# -------- HEADER --------
header = tk.Frame(window, bg="#E7D9FF", height=110)
header.pack(fill="x")

title = tk.Label(
    header,
    text="✨ To-Do Planner ✨",
    font=("Segoe UI", 22, "bold"),
    bg="#E7D9FF",
    fg="#6A4FBF"
)
title.pack(pady=25)

# -------- INPUT AREA --------
input_frame = tk.Frame(window, bg="#FDF7FF")
input_frame.pack(pady=15)

entry = tk.Entry(
    input_frame,
    font=("Segoe UI", 12),
    width=28,
    bd=0,
    bg="#FFF",
    fg="#6A4FBF",
    highlightthickness=2,
    highlightbackground="#D4C2FF",
    relief="flat"
)
entry.grid(row=0, column=0, ipady=6, padx=5)

add_button = tk.Button(
    input_frame,
    text="Add +",
    font=("Segoe UI", 11, "bold"),
    bg="#C8B6FF",
    fg="white",
    width=8,
    relief="flat",
    command=add_task
)
add_button.grid(row=0, column=1, padx=5)

# -------- LIST AREA --------
list_frame = tk.Frame(window, bg="#FDF7FF")
list_frame.pack()

task_listbox = tk.Listbox(
    list_frame,
    font=("Segoe UI", 13),
    width=35,
    height=15,
    bd=0,
    bg="#F7F3FF",
    fg="#6A4FBF",
    highlightcolor="#C8B6FF",
    selectbackground="#C8B6FF",
    relief="flat"
)
task_listbox.pack(pady=10)

# -------- BUTTON AREA --------
button_frame = tk.Frame(window, bg="#FDF7FF")
button_frame.pack(pady=10)

done_button = tk.Button(
    button_frame,
    text="✔ Done",
    font=("Segoe UI", 11, "bold"),
    bg="#A3E4D7",
    fg="white",
    width=12,
    relief="flat",
    command=mark_done
)
done_button.grid(row=0, column=0, padx=10)

delete_button = tk.Button(
    button_frame,
    text="🗑 Delete",
    font=("Segoe UI", 11, "bold"),
    bg="#F5A9A9",
    fg="white",
    width=12,
    relief="flat",
    command=delete_task
)
delete_button.grid(row=0, column=1, padx=10)

# -------- FOOTER --------
footer = tk.Label(
    window,
    text="✨ Stay organized, stay creative ✨",
    font=("Segoe UI", 10),
    bg="#FDF7FF",
    fg="#6A4FBF"
)
footer.pack(pady=10)

# -------- MAIN LOOP --------
window.mainloop()
