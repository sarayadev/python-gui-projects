from storage import load_habits, save_habits
from ui import create_ui

# Load saved habits
habits = load_habits()


# Add a new habit
def add_habit():

    habit = entry.get().strip()

    if habit:

        habits.append(habit)

        listbox.insert("end", f"• {habit}")

        save_habits(habits)

        entry.delete(0, "end")


def main():

    global window
    global entry
    global listbox

    # Create UI
    window, entry, listbox = create_ui(add_habit)

    # Load existing habits into listbox
    for habit in habits:
        listbox.insert("end", f"• {habit}")

    # Press Enter to add habit
    entry.bind(
        "<Return>",
        lambda event: add_habit()
    )

    window.mainloop()


if __name__ == "__main__":
    main()
