import random
import string

from storage import load_data, save_data
from ui import create_ui

# Load saved password data
data = load_data()


# Generate random password
def generate_password():

    letters = string.ascii_letters
    numbers = string.digits
    symbols = "!@#$%^&*"

    all_characters = letters + numbers + symbols

    password = "".join(
        random.choice(all_characters)
        for _ in range(14)
    )

    password_entry.delete(0, "end")
    password_entry.insert(0, password)


# Save password information
def save_password():

    website = website_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()

    if website and email and password:

        data[website] = {
            "email": email,
            "password": password
        }

        save_data(data)

        # Clear fields
        website_entry.delete(0, "end")
        password_entry.delete(0, "end")

        # Focus back on website field
        website_entry.focus()


def main():

    global window
    global website_entry
    global email_entry
    global password_entry

    (
        window,
        website_entry,
        email_entry,
        password_entry
    ) = create_ui(
        save_password,
        generate_password
    )

    # Focus cursor on website field
    website_entry.focus()

    # Press Enter to save password
    window.bind(
        "<Return>",
        lambda event: save_password()
    )

    window.mainloop()


if __name__ == "__main__":
    main()
