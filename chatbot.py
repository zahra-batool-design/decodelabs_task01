# ==========================================================
# SMART AI CHATBOT 
# ==========================================================

import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
from datetime import datetime
import csv
import os

# ==========================================================
# OPTIONAL PIL SUPPORT FOR LOGO
# ==========================================================

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except:
    PIL_AVAILABLE = False

# ==========================================================
# FILES
# ==========================================================

CSV_FILE = "chat_history.csv"
NOTES_FILE = "notes.txt"

# create files if not exist
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Time", "User", "Bot"])

if not os.path.exists(NOTES_FILE):
    open(NOTES_FILE, "w").close()

# ==========================================================
# SAVE CHAT
# ==========================================================

def save_chat(user, bot):
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), user, bot])

# ==========================================================
# BOT CORE ENGINE (INTELLIGENCE LAYER)
# ==========================================================

def bot_engine(msg):
    msg = msg.lower().strip()

    # greetings
    if msg in ["hi", "hello", "hey"]:
        return "Hello! I am your Smart AI Assistant 🤖"

    # identity
    if "your name" in msg:
        return "I am Smart AI Chatbot built in Python."

    # time
    if "time" in msg:
        return datetime.now().strftime("Time: %I:%M:%S %p")

    # date
    if "date" in msg:
        return datetime.now().strftime("Date: %d-%m-%Y")

    # study help
    if "study" in msg:
        return "📚 Study Plan: 25 min study + 5 min break (Pomodoro)"

    # motivation
    if "motivate" in msg:
        return "🔥 Keep going! Success comes from consistency."

    # python info
    if "python" in msg:
        return "🐍 Python is used in AI, ML, Web Development."

    # AI info
    if "ai" in msg:
        return "🧠 AI = Artificial Intelligence"
    
    # help
    if msg == "help":
        return (
            "Commands:\n"
            "- hello\n"
            "- time\n"
            "- date\n"
            "- study\n"
            "- motivate\n"
            "- calc 5+5\n"
            "- notes save/read\n"
            "- history\n"
        )

    # calculator
    if msg.startswith("calc"):
        try:
            expr = msg.replace("calc", "").strip()
            return f"Result = {eval(expr)}"
        except:
            return "Invalid calculation"

    # notes system
    if msg.startswith("note:"):
        note = msg.replace("note:", "").strip()
        with open(NOTES_FILE, "a", encoding="utf-8") as f:
            f.write(note + "\n")
        return "Note saved successfully ✅"

    if msg == "read notes":
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return f.read() or "No notes found"

    # fallback
    return "Sorry, I don't understand. Type 'help'"

# ==========================================================
# GUI ACTIONS
# ==========================================================

def send_message():
    user_msg = entry.get().strip()

    if user_msg == "":
        return

    chat_box.insert(tk.END, "You: " + user_msg + "\n")

    bot_msg = bot_engine(user_msg)

    chat_box.insert(tk.END, "Bot: " + bot_msg + "\n\n")

    save_chat(user_msg, bot_msg)

    entry.delete(0, tk.END)

    chat_box.see(tk.END)

def clear_chat():
    chat_box.delete(1.0, tk.END)

def exit_app():
    if messagebox.askyesno("Exit", "Are you sure?"):
        root.destroy()

# ==========================================================
# HISTORY WINDOW
# ==========================================================

def show_history():
    win = tk.Toplevel(root)
    win.title("Chat History")
    win.geometry("600x400")

    box = scrolledtext.ScrolledText(win)
    box.pack(fill=tk.BOTH, expand=True)

    with open(CSV_FILE, "r", encoding="utf-8") as f:
        box.insert(tk.END, f.read())

# ==========================================================
# SAVE CHAT TO FILE EXPORT
# ==========================================================

def export_chat():
    file = filedialog.asksaveasfilename(defaultextension=".txt")

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(chat_box.get(1.0, tk.END))

        messagebox.showinfo("Saved", "Chat exported successfully")

# ==========================================================
# MAIN WINDOW
# ==========================================================

root = tk.Tk()
root.title("SMART AI CHATBOT PRO")
root.geometry("800x700")
root.resizable(False, False)

# ==========================================================
# LOGO
# ==========================================================

if PIL_AVAILABLE:
    try:
        img = Image.open("logo.png")
        img = img.resize((120, 120))
        logo = ImageTk.PhotoImage(img)

        logo_label = tk.Label(root, image=logo)
        logo_label.image = logo
        logo_label.pack(pady=5)

    except:
        print("Logo not found")

# ==========================================================
# TITLE
# ==========================================================

tk.Label(
    root,
    text="SMART AI CHATBOT PRO",
    font=("Arial", 20, "bold")
).pack()

# ==========================================================
# CHAT BOX
# ==========================================================

chat_box = scrolledtext.ScrolledText(root, width=90, height=25)
chat_box.pack(pady=10)

chat_box.insert(tk.END, "Bot: Hello! Type 'help' for commands.\n\n")

# ==========================================================
# INPUT FIELD
# ==========================================================

entry = tk.Entry(root, width=55, font=("Arial", 12))
entry.pack()

entry.bind("<Return>", lambda e: send_message())

# ==========================================================
# BUTTONS FRAME
# ==========================================================

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Button(frame, text="Send", width=10, command=send_message).grid(row=0, column=0, padx=5)
tk.Button(frame, text="Clear", width=10, command=clear_chat).grid(row=0, column=1, padx=5)
tk.Button(frame, text="History", width=10, command=show_history).grid(row=0, column=2, padx=5)
tk.Button(frame, text="Export", width=10, command=export_chat).grid(row=0, column=3, padx=5)
tk.Button(frame, text="Exit", width=10, command=exit_app).grid(row=0, column=4, padx=5)

# ==========================================================
# START APP
# ==========================================================

root.mainloop()

# ==========================================================
# END OF PROGRAM 
# ==========================================================