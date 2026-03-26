from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 1
check_count = 1
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset():
    global reps
    global check_count
    reps = 1
    check_count = 1
    window.after_cancel(timer)
    timer_label.config(text="TIMER", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    checkmark_label.config(text="", fg=GREEN)

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    if reps == 1 or reps == 3 or reps == 5 or reps == 7:
        countdown(WORK_MIN*60)
        timer_label.config(text="WORK", fg=GREEN)
    elif reps == 2 or reps == 4 or reps == 6:
        countdown(SHORT_BREAK_MIN*60)
        timer_label.config(text="BREAK", fg=PINK)
    elif reps == 8:
        countdown(LONG_BREAK_MIN*60)
        timer_label.config(text="BREAK", fg=RED)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    global reps
    global check_count
    global timer
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_min == 0 and count_sec == 0:
        reps += 1

    if count_sec < 10:
        count_sec = "0" + str(count_sec)

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        timer = window.after(1000, countdown,count-1)
    else:
        start_timer()
        if reps == 2 or reps == 4 or reps == 6 or reps == 8:
            checkmark_label.config(text="✔"*check_count, fg=GREEN)
            check_count += 1

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

canvas = Canvas(window, width=250, height=250,bg=YELLOW,highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(125, 125, image=tomato_img)
timer_text = canvas.create_text(125,145,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))
canvas.pack()

timer_label = Label(text="TIMER", fg=GREEN, bg=YELLOW, font=(FONT_NAME,35, "bold"))
timer_label.place(x=50,y=-45)

checkmark_label = Label(fg=GREEN, bg=YELLOW)
checkmark_label.place(x=115,y=260)

start_button = Button(text="Start",bg=PINK, command=start_timer)
start_button.place(x=30,y=230)

reset_button = Button(text="Reset",bg=PINK, command=reset)
reset_button.place(x=180,y=230)
window.mainloop()