import tkinter as tk
from datetime import datetime

# ==========================================
# EID UL AZHA 2026 DATE
# ==========================================

EID_DATE = datetime(2026, 5, 27, 0, 0, 0)

# ==========================================
# WINDOW
# ==========================================

root = tk.Tk()
root.title("Eid ul Azha 2026 Live Counter")
root.geometry("1120x580")
root.configure(bg="#0b0b0b")
root.resizable(False, False)

# ==========================================
# TITLE
# ==========================================

title = tk.Label(
    root,
    text="TIME REMAINING",
    font=("Bahnschrift", 38, "bold"),
    bg="#0b0b0b",
    fg="white"
)

title.pack(pady=40)

# ==========================================
# MAIN FRAME
# ==========================================

main_frame = tk.Frame(root, bg="#0b0b0b")
main_frame.pack()

# ==========================================
# CREATE MODERN FLIP BOX
# ==========================================

def create_flip_box(parent, label_text):

    frame = tk.Frame(parent, bg="#0b0b0b")

    canvas = tk.Canvas(
        frame,
        width=240,
        height=260,
        bg="#0b0b0b",
        highlightthickness=0
    )

    canvas.pack()

    # SHADOW
    canvas.create_rectangle(
        18, 22, 222, 222,
        fill="#050505",
        outline=""
    )

    # MAIN BOX
    canvas.create_rectangle(
        10, 10, 210, 210,
        fill="#f5f5f5",
        outline="#d0d0d0",
        width=2
    )

    # TOP LIGHT
    canvas.create_rectangle(
        10, 10, 210, 100,
        fill="#ffffff",
        outline=""
    )

    # BOTTOM DARK
    canvas.create_rectangle(
        10, 100, 210, 210,
        fill="#e6e6e6",
        outline=""
    )

    # CENTER LINE
    canvas.create_line(
        10, 105, 210, 105,
        fill="#222222",
        width=4
    )

    # SIDE METAL PINS
    canvas.create_oval(
        -2, 92, 18, 112,
        fill="#8f8f8f",
        outline="#bdbdbd"
    )

    canvas.create_oval(
        202, 92, 222, 112,
        fill="#8f8f8f",
        outline="#bdbdbd"
    )

    # NUMBER TEXT
    number_text = canvas.create_text(
        110,
        105,
        text="00",
        fill="#111111",
        font=("Bahnschrift", 82, "bold")
    )

    # LABEL
    label = tk.Label(
        frame,
        text=label_text,
        font=("Bahnschrift", 26, "bold"),
        bg="#0b0b0b",
        fg="white"
    )

    label.pack(pady=18)

    return frame, canvas, number_text

# ==========================================
# CREATE BOXES
# ==========================================

days_frame, days_box, days_text = create_flip_box(main_frame, "DAYS")
hours_frame, hours_box, hours_text = create_flip_box(main_frame, "HOURS")
minutes_frame, minutes_box, minutes_text = create_flip_box(main_frame, "MINUTES")
seconds_frame, seconds_box, seconds_text = create_flip_box(main_frame, "SECONDS")

days_frame.grid(row=0, column=0, padx=12)
hours_frame.grid(row=0, column=1, padx=12)
minutes_frame.grid(row=0, column=2, padx=12)
seconds_frame.grid(row=0, column=3, padx=12)

# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="• EID UL AZHA 2026 •",
    font=("Bahnschrift", 18),
    bg="#0b0b0b",
    fg="#9a9a9a"
)

footer.pack(pady=30)

# ==========================================
# UPDATE COUNTER
# ==========================================

def update_counter():

    now = datetime.now()

    remaining = EID_DATE - now

    if remaining.total_seconds() > 0:

        days = remaining.days

        hours, remainder = divmod(
            remaining.seconds,
            3600
        )

        minutes, seconds = divmod(
            remainder,
            60
        )

        days_box.itemconfig(days_text, text=str(days).zfill(2))
        hours_box.itemconfig(hours_text, text=str(hours).zfill(2))
        minutes_box.itemconfig(minutes_text, text=str(minutes).zfill(2))
        seconds_box.itemconfig(seconds_text, text=str(seconds).zfill(2))

    else:

        days_box.itemconfig(days_text, text="00")
        hours_box.itemconfig(hours_text, text="00")
        minutes_box.itemconfig(minutes_text, text="00")
        seconds_box.itemconfig(seconds_text, text="00")

    root.after(1000, update_counter)

update_counter()

root.mainloop()
