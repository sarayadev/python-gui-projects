from tkinter import *
from data import load_words, get_random_card
from ui import create_ui

words = load_words()
current_card = {}


# Show next flash card
def next_card():

    global current_card

    current_card = get_random_card(words)

    canvas.itemconfig(
        card_text,
        text=current_card["French"]
    )


# Flip flash card
def flip_card():

    canvas.itemconfig(
        card_text,
        text=current_card["English"]
    )


def main():

    global window
    global canvas
    global card_text

    window, canvas, card_text = create_ui()

    button_style = {
    "font": ("Arial", 14, "bold"),
    "bg": "#6C7B47",
    "fg": "white",
    "activebackground": "#556B2F",
    "activeforeground": "white",
    "width": 12,
    "bd": 0
}

    next_button = Button(text="Next", command=next_card, **button_style)
    next_button.grid(row=1, column=0, pady=20)

    flip_button = Button(text="Flip", command=flip_card, **button_style)
    flip_button.grid(row=1, column=1, pady=20)

    next_card()

    window.mainloop()


if __name__ == "__main__":
    main()
