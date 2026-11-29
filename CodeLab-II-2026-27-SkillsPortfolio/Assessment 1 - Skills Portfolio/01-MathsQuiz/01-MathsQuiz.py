# Python Software Foundation - tkinter — Python interface to Tcl/Tk: https://docs.python.org/3/library/tkinter.html
from tkinter import *
import os
import random
from PIL import Image, ImageTk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

root = Tk()
root.title("Math Quiz")
root.geometry("480x440")
root.resizable(False, False)
root.config(bg="#0F172A")

BG_CARD = "#1E293B"
BG_PANEL = "#0F172A"
BORDER_ACCENT = "#38BDF8"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
ACCENT_GOLD = "#FACC15"

score = question_num = num1 = num2 = 0
attempt = 1
operation = "+"
correct_answer = 0
difficulty = "Easy"
question_bg_img = None
anim_jobs = []
icon_cache = {}


def load_assets():
    global question_bg_img, icon_cache
    for icon_file in ("bookwrite.webp", "brain_run.gif", "calcu.gif"):
        frames, i = [], 0
        try:
            with Image.open(os.path.join(BASE_DIR, icon_file)) as img:
                while True:
                    try:
                        img.seek(i)
                        frames.append(ImageTk.PhotoImage(img.copy().convert("RGBA").resize((58, 58), Image.BILINEAR)))
                        i += 1
                    except EOFError:
                        break
        except Exception:
            frames = []
        icon_cache[icon_file] = frames

    try:
        with Image.open(os.path.join(BASE_DIR, "mbackground.jpg")) as bg:
            question_bg_img = ImageTk.PhotoImage(bg.resize((448, 408), Image.BILINEAR))
    except Exception:
        question_bg_img = None


# GeeksforGeeks - Binding function in Tkinter - Python: https://www.geeksforgeeks.org/python/python-binding-function-in-tkinter/
def make_btn(parent, text, bg, hover, fg="#FFFFFF", w=22, sz=11, py=8, cmd=None):
    b = Button(
        parent, text=text, width=w, fg=fg, bg=bg, activebackground=hover,
        activeforeground=fg, font=("Roboto", sz, "bold"), relief=FLAT, bd=0,
        pady=py, cursor="hand2", command=cmd,
    )
    b.bind("<Enter>", lambda e: b.config(bg=hover))
    b.bind("<Leave>", lambda e: b.config(bg=bg))
    return b


# TutorialsPoint - How to stop Tkinter after function?: https://www.tutorialspoint.com/how-to-stop-tkinter-after-function
def clear_window():
    global anim_jobs
    for job in anim_jobs:
        try:
            root.after_cancel(job)
        except Exception:
            pass
    anim_jobs = []
    for w in root.winfo_children():
        w.destroy()


def create_card():
    card = Frame(root, bg=BG_CARD, highlightthickness=2, highlightbackground=BORDER_ACCENT)
    card.pack(expand=True, fill=BOTH, padx=14, pady=14)
    return card


def add_menu_row(parent, text, level, bg, hover, icon_file):
    row = Frame(parent, bg=BG_CARD)
    row.pack(pady=3)
    lbl = Label(row, bg=BG_CARD)

    # W3Schools - Python Try Except: https://www.w3schools.com/python/python_try_except.asp
    try:
        frames = icon_cache.get(icon_file, [])
        if frames:
            lbl.config(image=frames[0])
            lbl.image = frames[0]

            # TutorialsPoint - after method in Python Tkinter: https://www.tutorialspoint.com/article/after-method-in-python-tkinter
            def step(idx=0):
                if not lbl.winfo_exists():
                    return
                nxt = (idx + 1) % len(frames)
                lbl.config(image=frames[nxt])
                lbl.image = frames[nxt]
                anim_jobs.append(root.after(100, lambda: step(nxt)))

            if len(frames) > 1:
                anim_jobs.append(root.after(100, lambda: step(0)))
    except Exception:
        pass

    lbl.pack(side=LEFT, padx=(0, 8))
    make_btn(row, text, bg, hover, w=26, cmd=lambda: start_quiz(level)).pack(side=LEFT)


def displayMenu():
    clear_window()
    global score, question_num
    score = question_num = 0
    card = create_card()

    header = Frame(card, bg="#020617", pady=12)
    header.pack(fill=X)
    Label(header, text="MATH QUIZ", fg=ACCENT_GOLD, bg="#020617", font=("Roboto", 18, "bold")).pack()
    Label(header, text="10 Questions  •  2 Attempts per Question", fg=TEXT_MUTED, bg="#020617", font=("Roboto", 9)).pack(pady=(2, 0))

    Label(card, text="SELECT DIFFICULTY", fg=BORDER_ACCENT, bg=BG_CARD, font=("Roboto", 10, "bold")).pack(pady=(12, 8))
    add_menu_row(card, "Easy", "Easy", "#15803D", "#16A34A", "bookwrite.webp")
    add_menu_row(card, "Moderate", "Moderate", "#B45309", "#D97706", "brain_run.gif")
    add_menu_row(card, "Advanced", "Advanced", "#B91C1C", "#DC2626", "calcu.gif")


def start_quiz(level):
    global difficulty
    difficulty = level
    next_question()


def randomInt():
    if difficulty == "Easy":
        return random.randint(1, 9)
    if difficulty == "Moderate":
        return random.randint(10, 99)
    return random.randint(1000, 9999)


def next_question():
    global question_num, attempt, num1, num2, operation, correct_answer
    if question_num >= 10:
        displayResults()
        return

    question_num += 1
    attempt = 1
    num1, num2 = randomInt(), randomInt()
    operation = random.choice(["+", "-"])
    correct_answer = num1 + num2 if operation == "+" else num1 - num2
    displayProblem()


def displayProblem():
    clear_window()
    card = create_card()
    global answer_entry, feedback_label, attempts_lbl, question_bg_img

    if question_bg_img is not None:
        Label(card, image=question_bg_img, bg=BG_CARD).place(x=0, y=0, relwidth=1, relheight=1)

    banner = Frame(card, bg="#020617", padx=14, pady=10)
    banner.pack(fill=X)
    Label(banner, text=f"QUESTION {question_num}/10", fg=ACCENT_GOLD, bg="#020617", font=("Roboto", 11, "bold")).pack(side=LEFT)
    Label(banner, text=f"SCORE: {score}", fg="#4ADE80", bg="#020617", font=("Roboto", 11, "bold")).pack(side=RIGHT)

    prog = Frame(card, bg="#020617")
    prog.pack(fill=X, padx=16, pady=(10, 4))
    for i in range(1, 11):
        Frame(prog, bg=BORDER_ACCENT if i <= question_num else "#334155", height=5).pack(side=LEFT, expand=True, fill=X, padx=2)

    top = Frame(card, bg=BG_PANEL)
    top.pack(fill=X, padx=16, pady=(6, 4))
    colors = {"Easy": "#22C55E", "Moderate": "#F59E0B", "Advanced": "#EF4444"}
    Label(top, text=f"● {difficulty.upper()}", fg=colors.get(difficulty, TEXT_PRIMARY), bg=BG_PANEL, padx=8, pady=2, font=("Roboto", 9, "bold")).pack(side=LEFT)
    attempts_lbl = Label(top, text="Tries: ● ●", fg=TEXT_MUTED, bg=BG_PANEL, padx=8, pady=2, font=("Roboto", 9, "bold"))
    attempts_lbl.pack(side=LEFT, padx=8)
    make_btn(top, "Menu", "#334155", "#475569", w=7, sz=9, py=3, cmd=displayMenu).pack(side=RIGHT)

    box = Frame(card, bg=BG_PANEL, highlightthickness=1, highlightbackground="#334155", pady=14)
    box.pack(fill=X, padx=24, pady=(8, 10))
    Label(box, text=f"{num1}  {operation}  {num2}  =", fg=TEXT_PRIMARY, bg=BG_PANEL, font=("Roboto", 24, "bold")).pack()

    answer_entry = Entry(
        card, font=("Roboto", 16, "bold"), justify="center", width=12,
        bg="#F8FAFC", fg="#0F172A", relief=FLAT,
        highlightthickness=2, highlightbackground="#64748B", highlightcolor=BORDER_ACCENT,
    )
    answer_entry.pack(pady=4, ipady=5)
    answer_entry.focus()
    answer_entry.bind("<Return>", lambda e: isCorrect())

    feedback_label = Label(card, text="Type your answer and press Enter", fg=TEXT_MUTED, bg=BG_PANEL, padx=10, pady=3, font=("Roboto", 10, "bold"))
    feedback_label.pack(pady=(8, 6))
    make_btn(card, "Submit Answer", ACCENT_GOLD, "#EAB308", fg="#0F172A", w=20, sz=11, py=8, cmd=isCorrect).pack(pady=(4, 14))


def isCorrect():
    global score, attempt, correct_answer

    try:
        ans = int(answer_entry.get())
    except ValueError:
        answer_entry.config(highlightbackground="#FACC15", highlightcolor="#FACC15")
        feedback_label.config(text="Please enter a valid whole number!", fg="#FACC15", bg="#334155", padx=10, pady=3)
        return

    if ans == correct_answer:
        answer_entry.config(highlightbackground="#22C55E", highlightcolor="#22C55E")
        score += 10 if attempt == 1 else 5
        msg = "✓ Correct! +10 points" if attempt == 1 else "✓ Correct on 2nd try! +5 points"
        feedback_label.config(text=msg, fg="#DCFCE7", bg="#15803D", padx=12, pady=4)
        root.after(1000, next_question)
    else:
        answer_entry.config(highlightbackground="#EF4444", highlightcolor="#EF4444")
        if attempt == 1:
            attempt = 2
            attempts_lbl.config(text="Tries: ● ○", fg="#FBBF24")
            answer_entry.delete(0, END)
            feedback_label.config(text="✕ Incorrect — 1 attempt left!", fg="#FEF3C7", bg="#B45309", padx=12, pady=4)
        else:
            attempts_lbl.config(text="Tries: ○ ○", fg="#F87171")
            feedback_label.config(text=f"✕ Out of tries! Answer: {correct_answer}", fg="#FEE2E2", bg="#B91C1C", padx=12, pady=4)
            root.after(1500, next_question)


def displayResults():
    clear_window()
    grades = [
        (90, "A+", "#4ADE80", "Outstanding math skills!"),
        (80, "A", "#4ADE80", "Great job!"),
        (70, "B", "#38BDF8", "Solid performance!"),
        (60, "C", "#FACC15", "Good effort—keep practicing!"),
        (50, "D", "#FB923C", "You passed—try aiming higher!"),
        (0, "F", "#F87171", "Keep practicing and try again!"),
    ]
    rank, color, msg = next(g[1:] for g in grades if score >= g[0])

    card = create_card()
    banner = Frame(card, bg="#020617", pady=12)
    banner.pack(fill=X)
    Label(banner, text="QUIZ COMPLETE!", fg=ACCENT_GOLD, bg="#020617", font=("Roboto", 16, "bold")).pack()

    badge = Frame(card, bg=BG_PANEL, highlightthickness=2, highlightbackground=color, padx=24, pady=8)
    badge.pack(pady=(14, 6))
    Label(badge, text="GRADE", fg=TEXT_MUTED, bg=BG_PANEL, font=("Roboto", 8, "bold")).pack()
    Label(badge, text=rank, fg=color, bg=BG_PANEL, font=("Roboto", 26, "bold")).pack()

    Label(card, text=f"Final Score: {score} / 100", fg=TEXT_PRIMARY, bg=BG_CARD, font=("Roboto", 14, "bold")).pack(pady=(2, 2))
    Label(card, text=msg, fg=TEXT_MUTED, bg=BG_CARD, font=("Roboto", 10)).pack(pady=(0, 12))

    row = Frame(card, bg=BG_CARD)
    row.pack(pady=(4, 14))
    make_btn(row, "Play Again", ACCENT_GOLD, "#EAB308", fg="#0F172A", w=11, sz=10, py=7, cmd=displayMenu).pack(side=LEFT, padx=5)
    make_btn(row, "Menu", "#1E3A5F", "#2563EB", w=9, sz=10, py=7, cmd=displayMenu).pack(side=LEFT, padx=5)
    make_btn(row, "Quit", "#334155", "#475569", w=9, sz=10, py=7, cmd=root.destroy).pack(side=LEFT, padx=5)


load_assets()
displayMenu()
root.mainloop()
