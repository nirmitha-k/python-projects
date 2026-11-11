#GUI countdown timer app
#work 25 minutes
#break 5 min

import tkinter as tk

# Create the main window and initialize the Tcl interpreter
# Each instance has its own associated Tcl interpreter

WORK_MIN = 1
BREAK_MIN = 1
time_left = WORK_MIN * 60
is_work =True
is_running = False
after_id = None

def tick():
    global after_id,time_left
    if time_left>0:
        time_left -=1
    mins,secs = divmod(time_left,60)
    label.config(text=f"{mins:02d}:{secs:02d}")
    if time_left==0:
        switch_mode()
    after_id = root.after(1000,tick)  # wait 1000ms and then run tick again


def start():
    global is_running
    if is_running:
        return
    is_running = True
    tick()

def stop():
    global is_running,after_id
    is_running = False
    root.after_cancel(after_id)

def switch_mode():
    global is_work,time_left
    is_work = not(is_work)
    if is_work == True:
        time_left = WORK_MIN * 60
    else:
        time_left = BREAK_MIN * 60
    if is_work:
        mode.config(text="work")
    else:
        mode.config(text="break")

root = tk.Tk()
root.title("Pomodoro")

label = tk.Label(root,text="01:00")
mode = tk.Label(root,text="Work")
label.pack()
mode.pack()

btn = tk.Button(root,text="start",command=start)
btn.pack()

stop_btn = tk.Button(root,text="stop",command=stop)
stop_btn.pack()

root.mainloop()