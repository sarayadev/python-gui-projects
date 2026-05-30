from tkinter import *
from constants import *

def create_ui(start_cmd, reset_cmd, pause_cmd):
    window = Tk()
    window.title("Pomodoro Timer")
    window.config(padx=100, pady=50, bg=YELLOW)

    timer_label = Label(window, text="Timer", font=(FONT_NAME, 35, "bold"), fg=GREEN, bg=YELLOW)
    timer_label.grid(row=0, column=1)

    canvas = Canvas(window, width=200, height=224, bg=YELLOW, highlightthickness=0)
    canvas.grid(row=1, column=1)

    tomato_img = PhotoImage(file="pomodoro_timer\\tomato.png")
    canvas.create_image(100, 102, image=tomato_img)
    canvas.image = tomato_img

    timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))

    Button(window, text="Start", command=start_cmd, bg=START_BUTTON_COLOR, highlightthickness=0).grid(row=2, column=0)
    Button(window, text="Reset", command=reset_cmd, bg=PINK, highlightthickness=0).grid(row=2, column=2)
    pause_button = Button(window, text="Pause", command=pause_cmd, bg=PAUSE_BUTTON_COLOR, fg="white", highlightthickness=0)
    pause_button.grid(row=2, column=1)

    check_label = Label(window, fg=GREEN, bg=YELLOW, font=(FONT_NAME, 16))
    check_label.grid(row=3, column=1)

    return window, timer_label, canvas, timer_text, check_label, pause_button