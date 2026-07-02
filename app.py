import tkinter as tk
from tkinter import ttk

# Create main window
root = tk.Tk()
root.title("Floridino's Catering Hub")
root.geometry("1000x700")
root.configure(bg="#F7F4EE")

# ---------- Header ----------
title = tk.Label(
    root,
    text="🍕 Floridino's Catering Hub",
    font=("Helvetica", 24, "bold"),
    bg="#F7F4EE",
    fg="#8B1E1E"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Helping Grow Catering One Relationship at a Time",
    font=("Helvetica", 12),
    bg="#F7F4EE",
    fg="#444444"
)
subtitle.pack()

# ---------- Current Opportunities ----------
frame = tk.LabelFrame(
    root,
    text="Current Marketing Opportunities",
    padx=15,
    pady=15
)
frame.pack(fill="x", padx=25, pady=25)

opportunities = [
    "🍎 Teacher Appreciation",
    "🎓 Graduation",
    "🏈 Athletic Banquets",
    "🏫 Staff Meetings",
    "⛪ Church Events",
    "❤️ Nonprofit Events"
]

for item in opportunities:
    tk.Label(frame, text=item, anchor="w").pack(fill="x")

# ---------- Search ----------
search_frame = tk.Frame(root, bg="#F7F4EE")
search_frame.pack(fill="x", padx=25)

tk.Label(
    search_frame,
    text="Search:",
    bg="#F7F4EE",
    font=("Helvetica", 12, "bold")
).pack(side="left")

search = ttk.Entry(search_frame, width=50)
search.pack(side="left", padx=10)

# ---------- Buttons ----------
button_frame = tk.Frame(root, bg="#F7F4EE")
button_frame.pack(pady=35)

buttons = [
    "Schools",
    "Churches",
    "Businesses",
    "Nonprofits",
    "Wedding Venues"
]

for text in buttons:
    ttk.Button(button_frame, text=text).pack(side="left", padx=10)

# ---------- Footer ----------
footer = tk.Label(
    root,
    text="Created exclusively for Floridino's Pizza & Pasta",
    bg="#F7F4EE",
    fg="gray"
)
footer.pack(side="bottom", pady=20)

root.mainloop()