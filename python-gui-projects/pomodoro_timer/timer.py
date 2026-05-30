import math
from constants import *

# Determine which timer session should run

def get_session(reps):
    if reps % 8 == 0:
        return LONG_BREAK_MIN * 60, "Break", RED
    elif reps % 2 == 0:
        return SHORT_BREAK_MIN * 60, "Break", PINK
    else:
        return WORK_MIN * 60, "Work", GREEN

# Format seconds into MM:SS

def format_time(count):

    mins = math.floor(count / 60)
    secs = count % 60

    if secs < 10:
        secs = f"0{secs}"

    return f"{mins}:{secs}"