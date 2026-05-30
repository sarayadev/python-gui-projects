from tkinter import *


# Create application UI
def create_ui(add_cmd):

    window = Tk()

    window.title("Habit Tracker")
    window.geometry("420x500")
    window.config(
        bg="#1E1E2E",
        padx=25,
        pady=25
    )

    # Title
    title = Label(
        text="Daily Habit Tracker",
        font=("Arial", 22, "bold"),
        fg="white",
        bg="#1E1E2E"
    )
    title.pack(pady=(0, 20))

    # Input frame
    input_frame = Frame(
        window,
        bg="#1E1E2E"
    )
    input_frame.pack(fill="x")

    # Habit entry
    entry = Entry(
        input_frame,
        width=24,
        font=("Arial", 14),
        bd=0
    )
    entry.pack(
        side="left",
        padx=(0, 10),
        ipady=8
    )

    # Add button
    add_button = Button(
        input_frame,
        text="Add",
        font=("Arial", 12, "bold"),
        bg="#6C63FF",
        fg="white",
        activebackground="#5848E5",
        activeforeground="white",
        bd=0,
        padx=15,
        pady=8,
        command=add_cmd
    )
    add_button.pack(side="left")

    # Listbox frame
    list_frame = Frame(
        window,
        bg="#1E1E2E"
    )
    list_frame.pack(
        fill="both",
        expand=True,
        pady=20
    )

    # Scrollbar
    scrollbar = Scrollbar(list_frame)
    scrollbar.pack(side="right", fill="y")

    # Habit list
    listbox = Listbox(
        list_frame,
        font=("Arial", 13),
        bg="#2A2A40",
        fg="white",
        selectbackground="#6C63FF",
        bd=0,
        height=15,
        yscrollcommand=scrollbar.set
    )

    listbox.pack(
        fill="both",
        expand=True
    )

    scrollbar.config(command=listbox.yview)

    return window, entry, listbox
