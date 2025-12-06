
from tkinter import Tk, Label, Entry, Text, Button, messagebox

# ===== Main Window =====
r = Tk()
r.geometry("430x460")
r.title("VIDEO GAME Form")
r.configure(bg="#EE8ADB")

# ===== Title =====
Label(
    r,
    text="Share Your VIDEO GAME",
    font=("Segoe UI", 20, "bold"),
    bg="#EE8ADB",
    fg="#E0E6ED"
).pack(pady=25)

# ===== Name Field =====
Label(
    r,
    text="Full Name:",
    font=("Segoe UI", 12, "bold"),
    bg="#EE8ADB",
    fg="#D61385"
).pack()
name = Entry(
    r,
    font=("Segoe UI", 12),
    width=32,
    bg="#E2D3DF",
    fg="white",
    insertbackground="white",
    bd=1,
    relief="flat"
)
name.pack(pady=6)

# ===== Rating Field =====

# ===== Comment Field =====
Label(
    r,
    text="Your Comments:",
    font=("Segoe UI", 12, "bold"),
    bg="#FD00BA",
    fg="#AAB7C4"
).pack()
comment = Text(
    r,
    width=32,
    height=5,
    font=("Segoe UI", 12),
    bg="#E3C6DA",
    fg="white",
    insertbackground="white",
    bd=1,
    relief="flat"
)
comment.pack(pady=6)

# ===== Button Function =====
def submit_VIDEO ():
    n = name.get()
    rt = rating.get()
    c = comment.get("1.0", "end").strip()

    if n == "" or rt == "" or c == "":
        messagebox.showerror("Error", "Please fill all fields!")
        return

    if not rt.isdigit() or not (1 <= int(rt) <= 5):
        messagebox.showerror("Error", "Rating must be between 1 and 5.")
        return

    messagebox.showinfo("Submitted", "Your REVIEW has been sent. Thank you!")

# ===== Submit Button =====
Button(
    r,
    text="Submit VIDEO GAME",
    command=submit_VIDEO ,
    bg="#0F030D",
    fg="white",
    activebackground="#210A1E",
    activeforeground="white",
    font=("Segoe UI", 13, "bold"),
    width=18,
    height=1,
    bd=0,
    relief="flat"
).pack(pady=25)

r.mainloop()
