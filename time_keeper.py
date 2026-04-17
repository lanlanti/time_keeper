import tkinter as tk
import csv
import os
from datetime import datetime

CSV_FILE = os.path.join(os.path.dirname(__file__), "time_log.csv")

BG        = "#0f0f13"
CARD      = "#1a1a24"
BORDER    = "#2a2a38"
GREEN     = "#00d26a"
GREEN_DIM = "#00a854"
RED       = "#ff4d6d"
RED_DIM   = "#cc2a47"
MUTED     = "#6b6b80"
WHITE     = "#f0f0f5"
FONT      = "SF Pro Display"


def ensure_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            csv.writer(f).writerow(["date", "clock_in", "clock_out", "duration_minutes"])


def last_entry():
    if not os.path.exists(CSV_FILE):
        return None
    with open(CSV_FILE, "r") as f:
        rows = list(csv.DictReader(f))
    if rows and rows[-1]["clock_out"] == "":
        return rows[-1]
    return None


def do_clock_in():
    if last_entry() is not None:
        return
    now = datetime.now()
    with open(CSV_FILE, "a", newline="") as f:
        csv.writer(f).writerow([now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S"), "", ""])
    update_state()


def do_clock_out():
    entry = last_entry()
    if entry is None:
        return
    now = datetime.now()
    clock_in_dt = datetime.strptime(f"{entry['date']} {entry['clock_in']}", "%Y-%m-%d %H:%M:%S")
    duration = round((now - clock_in_dt).total_seconds() / 60, 1)

    with open(CSV_FILE, "r") as f:
        rows = list(csv.DictReader(f))
    rows[-1]["clock_out"] = now.strftime("%H:%M:%S")
    rows[-1]["duration_minutes"] = duration
    with open(CSV_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "clock_in", "clock_out", "duration_minutes"])
        writer.writeheader()
        writer.writerows(rows)

    last_session_var.set(f"Last session  {duration} min")
    update_state()


def update_state():
    entry = last_entry()
    clocked_in = entry is not None

    if clocked_in:
        status_dot.config(fg=GREEN)
        status_label.config(text="C L O C K E D  I N", fg=GREEN)
        btn_in.config(state="disabled",  bg=BORDER,    fg=MUTED,  activebackground=BORDER,   cursor="arrow")
        btn_out.config(state="normal",   bg=RED,       fg=WHITE,  activebackground=RED_DIM,  cursor="hand2")
    else:
        status_dot.config(fg=MUTED)
        status_label.config(text="C L O C K E D  O U T", fg=MUTED)
        btn_in.config(state="normal",    bg=GREEN,     fg=BG,     activebackground=GREEN_DIM, cursor="hand2")
        btn_out.config(state="disabled", bg=BORDER,    fg=MUTED,  activebackground=BORDER,    cursor="arrow")


def tick():
    now = datetime.now()
    clock_var.set(now.strftime("%H:%M:%S"))

    entry = last_entry()
    if entry:
        cin = datetime.strptime(f"{entry['date']} {entry['clock_in']}", "%Y-%m-%d %H:%M:%S")
        elapsed = int((now - cin).total_seconds())
        h, rem = divmod(elapsed, 3600)
        m, s   = divmod(rem, 60)
        timer_var.set(f"{h:02d}:{m:02d}:{s:02d}")
    else:
        timer_var.set("--:--:--")

    root.after(1000, tick)


# ── build window ──────────────────────────────────────────────────────────────

ensure_csv()

root = tk.Tk()
root.title("Time Keeper")
root.geometry("360x420")
root.resizable(False, False)
root.config(bg=BG)

# header
hdr = tk.Frame(root, bg=BG)
hdr.pack(fill="x", padx=28, pady=(28, 0))
tk.Label(hdr, text="T I M E  K E E P E R", bg=BG, fg=MUTED,
         font=(FONT, 10, "bold")).pack(anchor="w")

# live clock
clock_var = tk.StringVar()
tk.Label(root, textvariable=clock_var, bg=BG, fg=WHITE,
         font=(FONT, 46, "bold")).pack(pady=(6, 0))

# date
date_str = datetime.now().strftime("%A, %d %B %Y")
tk.Label(root, text=date_str, bg=BG, fg=MUTED,
         font=(FONT, 11)).pack()

# divider
tk.Frame(root, bg=BORDER, height=1).pack(fill="x", padx=28, pady=18)

# status row
status_row = tk.Frame(root, bg=BG)
status_row.pack()
status_dot = tk.Label(status_row, text="●", bg=BG, font=(FONT, 12))
status_dot.pack(side="left", padx=(0, 6))
status_label = tk.Label(status_row, bg=BG, font=(FONT, 11, "bold"))
status_label.pack(side="left")

# session timer
timer_var = tk.StringVar(value="--:--:--")
tk.Label(root, textvariable=timer_var, bg=BG, fg=WHITE,
         font=(FONT, 32, "bold")).pack(pady=(4, 0))
tk.Label(root, text="session time", bg=BG, fg=MUTED,
         font=(FONT, 10)).pack()

# last session hint
last_session_var = tk.StringVar(value="")
tk.Label(root, textvariable=last_session_var, bg=BG, fg=MUTED,
         font=(FONT, 10)).pack(pady=(2, 0))

# buttons
btn_row = tk.Frame(root, bg=BG)
btn_row.pack(pady=22)

btn_in = tk.Button(btn_row, text="Clock In", width=11, height=2,
                   font=(FONT, 13, "bold"), relief="flat", bd=0,
                   command=do_clock_in)
btn_in.pack(side="left", padx=8)

btn_out = tk.Button(btn_row, text="Clock Out", width=11, height=2,
                    font=(FONT, 13, "bold"), relief="flat", bd=0,
                    command=do_clock_out)
btn_out.pack(side="left", padx=8)

update_state()
tick()
root.mainloop()
