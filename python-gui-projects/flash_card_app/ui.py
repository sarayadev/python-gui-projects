from tkinter import *

BACKGROUND_COLOR = "#F7F3E9"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#333333"
BUTTON_COLOR = "#6C7B47"
BUTTON_TEXT = "#FFFFFF"

def create_ui():
    window = Tk()
    window.title("Flash Card App")
    window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

    canvas = Canvas(
        width=600,
        height=400,
        bg=BACKGROUND_COLOR,
        highlightthickness=0
    )
    canvas.grid(row=0, column=0, columnspan=2)

    card = canvas.create_rectangle(
        50, 50, 550, 350,
        fill=CARD_COLOR,
        outline=""
    )

    card_text = canvas.create_text(
        300,
        200,
        text="",
        font=("Arial", 28, "bold"),
        fill=TEXT_COLOR,
        width=500
    )

    return window, canvas, card_text
