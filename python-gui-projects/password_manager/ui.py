from tkinter import *


# Create password manager interface
def create_ui(save_cmd, generate_cmd):

    window = Tk()

    window.title("Password Manager")
    window.geometry("450x450")

    window.config(
        bg="#1E1E2E",
        padx=30,
        pady=30
    )

    # Title
    title = Label(
        text="Secure Password Manager",
        font=("Arial", 22, "bold"),
        fg="white",
        bg="#1E1E2E"
    )
    title.pack(pady=(0, 25))

    # Website label
    website_label = Label(
        text="Website",
        font=("Arial", 11),
        fg="white",
        bg="#1E1E2E"
    )
    website_label.pack(anchor="w")

    # Website entry
    website_entry = Entry(
        width=35,
        font=("Arial", 13),
        bd=0
    )

    website_entry.pack(
        pady=(5, 15),
        ipady=8
    )

    # Email label
    email_label = Label(
        text="Email / Username",
        font=("Arial", 11),
        fg="white",
        bg="#1E1E2E"
    )
    email_label.pack(anchor="w")

    # Email entry
    email_entry = Entry(
        width=35,
        font=("Arial", 13),
        bd=0
    )

    email_entry.pack(
        pady=(5, 25),
        ipady=8
    )

    # Password label
    password_label = Label(
        text="Password",
        font=("Arial", 11),
        fg="white",
        bg="#1E1E2E"
    )
    password_label.pack(anchor="w")

    # Password frame
    password_frame = Frame(
        window,
        bg="#1E1E2E"
    )

    password_frame.pack(
        pady=(5, 25),
        fill="x"
    )

    # Password entry
    password_entry = Entry(
        password_frame,
        width=24,
        font=("Arial", 13),
        bd=0,
        show="•"
    )

    password_entry.pack(
        side="left",
        ipady=8
    )

    # Generate password button
    generate_button = Button(
        password_frame,
        text="Generate",
        command=generate_cmd,
        font=("Arial", 10, "bold"),
        bg="#3AAFA9",
        fg="white",
        bd=0,
        padx=10,
        pady=8,
        cursor="hand2"
    )

    generate_button.pack(
        side="left",
        padx=(10, 0)
    )

    # Save button
    save_button = Button(
        text="Save Password",
        command=save_cmd,
        font=("Arial", 12, "bold"),
        bg="#6C63FF",
        fg="white",
        activebackground="#5848E5",
        activeforeground="white",
        bd=0,
        padx=20,
        pady=10,
        cursor="hand2"
    )

    save_button.pack(fill="x")

    return (
        window,
        website_entry,
        email_entry,
        password_entry
    )
