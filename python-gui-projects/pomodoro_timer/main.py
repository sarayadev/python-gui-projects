from ui import create_ui
from timer import get_session, format_time
from constants import GREEN

# App state
reps = 0
timer = None
timer_running = False
paused = False
remaining_time = 0
pause_button = None


def start_timer():
    global reps, timer_running, paused, remaining_time

    if timer_running:
        return

    timer_running = True
    paused = False
    reps += 1

    # Get session type and duration (work/break)
    remaining_time, session_type, color = get_session(reps)

    timer_label.config(text=session_type, fg=color)
    count_down(remaining_time)


def pause_timer():
    global timer, paused, timer_running, remaining_time, pause_button
    if timer_running:
        if timer:
            window.after_cancel(timer)

        paused = True
        timer_running = False
        pause_button.config(text="Resume")
        
    else:
        if remaining_time > 0:
            paused = False
            timer_running = True
            pause_button.config(text="Pause")
            count_down(remaining_time)


def reset_timer():
    global reps, timer, timer_running, paused, remaining_time

    reps = 0
    timer_running = False
    paused = False
    remaining_time = 0

    if timer:
        window.after_cancel(timer)

    timer_label.config(text="Timer", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    check_label.config(text="")
    pause_button.config(text="Pause")


def count_down(count):
    global timer, remaining_time, timer_running

    remaining_time = count
    canvas.itemconfig(timer_text, text=format_time(count))

    if count > 0:
        timer = window.after(1000, count_down, count - 1)
    else:
        timer_running = False
        check_label.config(text="✔" * (reps // 2))
        start_timer()


def main():
    global window, timer_label, canvas, timer_text, check_label, pause_button

    window, timer_label, canvas, timer_text, check_label, pause_button = create_ui(
        start_timer,
        reset_timer,
        pause_timer
    )
    
    window.mainloop()


if __name__ == "__main__":
    main()