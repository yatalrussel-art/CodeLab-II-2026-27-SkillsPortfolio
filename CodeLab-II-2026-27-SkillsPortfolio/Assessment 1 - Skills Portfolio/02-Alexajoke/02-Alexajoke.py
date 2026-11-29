# Python Software Foundation - tkinter — Python interface to Tcl/Tk: https://docs.python.org/3/library/tkinter.html
from tkinter import *
import os
import random

# Set up main window
main = Tk()
main.title("Alexa Joke Assistant")
main.geometry("580x440")
main.config(bg="#1E293B")

# Base path of this script's folder
# W3Schools - Python os Module: https://www.w3schools.com/python/module_os.asp
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Track current joke and speaker timer
current_setup = ""
current_punchline = ""
has_active_joke = False
reset_job = None


# TkDocs - PhotoImage: https://tkdocs.com/pyref/photoimage.html
def get_speaker(name, size=175):
    # Load png from script folder and resize near target size
    img_path = os.path.join(BASE_DIR, name + ".png")
    # W3Schools - Python Try Except: https://www.w3schools.com/python/python_try_except.asp
    try:
        img = PhotoImage(file=img_path)
        largest = max(img.width(), img.height())
        if largest > size:
            return img.subsample(max(1, round(largest / size)), max(1, round(largest / size)))
        if largest < size:
            return img.zoom(max(1, round(size / largest)), max(1, round(size / largest)))
        return img
    except TclError:
        return None


idle_img = get_speaker("speaker_idle")
move_img = get_speaker("speaker_move")


def set_speaker(moving):
    # Switch between active talking image and idle speaker image
    global reset_job
    if reset_job is not None:
        # TutorialsPoint - How to stop Tkinter after function?: https://www.tutorialspoint.com/article/how-to-stop-tkinter-after-function
        main.after_cancel(reset_job)
        reset_job = None

    if moving and move_img is not None:
        speaker_label.config(image=move_img, text="")
        # TutorialsPoint - after method in Python Tkinter: https://www.tutorialspoint.com/article/after-method-in-python-tkinter
        reset_job = main.after(2000, lambda: set_speaker(False))
    elif idle_img is not None:
        speaker_label.config(image=idle_img, text="")
    else:
        speaker_label.config(image="", text="[Talking]" if moving else "[Idle]", fg="#FFFFFF", font=("Roboto", 10, "bold"))


# W3Schools - Python File Open: https://www.w3schools.com/python/python_file_open.asp
# W3Schools - Python Try Except: https://www.w3schools.com/python/python_try_except.asp
def load_joke():
    # Load randomJokes.txt from script folder and split setup and punchline
    global current_setup, current_punchline, has_active_joke
    jokes_path = os.path.join(BASE_DIR, "randomJokes.txt")
    try:
        with open(jokes_path, "r") as file:
            jokes = [line.strip() for line in file.readlines() if line.strip()]

        if not jokes:
            current_setup = "No jokes found in file."
            current_punchline = ""
            has_active_joke = False
            return

        line = random.choice(jokes)
        if "?" in line:
            parts = line.split("?", 1)
            current_setup = parts[0] + "?"
            current_punchline = parts[1].strip()
        else:
            current_setup = line
            current_punchline = "No punchline found."
        has_active_joke = True
    except FileNotFoundError:
        current_setup = "Error: randomJokes.txt not found!"
        current_punchline = ""
        has_active_joke = False


def tell_joke():
    # Keep current joke if already shown; otherwise load the first joke
    if not has_active_joke:
        load_joke()
        punchline_label.config(text="")
        set_speaker(False)
    setup_label.config(text=current_setup)


def next_joke():
    # Load and display a new joke
    load_joke()
    setup_label.config(text=current_setup)
    punchline_label.config(text="")
    set_speaker(False)


def show_punchline():
    # Show punchline and animate speaker for 2 seconds
    if has_active_joke:
        punchline_label.config(text=current_punchline)
        set_speaker(True)


def open_joke_screen():
    # Hide start menu and show main joke screen
    menu_screen.pack_forget()
    joke_screen.pack(side=TOP, expand=YES, fill=BOTH)


def open_menu_screen():
    # Reset back to start menu
    global current_setup, current_punchline, has_active_joke
    current_setup = ""
    current_punchline = ""
    has_active_joke = False
    setup_label.config(text="Click 'Alexa tell me a Joke' to start!")
    punchline_label.config(text="")
    set_speaker(False)
    joke_screen.pack_forget()
    menu_screen.pack(side=TOP, expand=YES, fill=BOTH)


# Main card with faded outline
outer_box = Frame(main, bg="#386A9B", highlightthickness=2, highlightbackground="#93C5FD")
outer_box.pack(side=TOP, expand=YES, fill=BOTH, padx=14, pady=14)

# Top banner
Label(outer_box, text="ALEXA JOKE ASSISTANT", fg="#FDE047", bg="#001111", font=("Roboto", 14, "bold")).pack(side=TOP, fill=X, padx=14, pady=(14, 6), ipady=8)

# Start menu screen
menu_screen = Frame(outer_box, bg="#386A9B", padx=20, pady=20)
menu_screen.pack(side=TOP, expand=YES, fill=BOTH)

menu_box = Frame(menu_screen, bg="#386A9B", padx=24, pady=24, highlightthickness=2, highlightbackground="#93C5FD")
menu_box.pack(side=TOP, expand=YES)

Label(menu_box, text="WELCOME TO JOKE TIME", fg="#FDE047", bg="#386A9B", font=("Roboto", 16, "bold")).pack(side=TOP, pady=(0, 8))
Label(menu_box, text="Press Start to open the joke assistant.", fg="#FFFFFF", bg="#386A9B", font=("Roboto", 11)).pack(side=TOP, pady=(0, 16))
Button(menu_box, text="Start", fg="#FDE047", bg="#001111", font=("Roboto", 11, "bold"), width=22, pady=8, command=open_joke_screen).pack(side=TOP, pady=(0, 8))
Button(menu_box, text="Quit", fg="#FFFFFF", bg="#1E293B", font=("Roboto", 10, "bold"), width=22, pady=6, command=main.destroy).pack(side=TOP)

# Main joke screen
joke_screen = Frame(outer_box, bg="#386A9B", padx=20, pady=18)
content_box = Frame(joke_screen, bg="#386A9B")
content_box.pack(side=TOP, expand=YES)

# Speaker image inside a faded outline box
left_col = Frame(content_box, bg="#386A9B", padx=12, pady=12, highlightthickness=2, highlightbackground="#93C5FD")
left_col.pack(side=LEFT, padx=(0, 18), pady=6)
speaker_label = Label(left_col, bg="#386A9B")
speaker_label.pack(side=TOP)
set_speaker(False)

# Joke text and stacked buttons on the right
right_col = Frame(content_box, bg="#386A9B")
right_col.pack(side=LEFT, pady=6)

Label(right_col, text="Alexa Joke Time", fg="#FDE047", bg="#386A9B", font=("Roboto", 16, "bold"), anchor="w").pack(side=TOP, fill=X, pady=(0, 6))
setup_label = Label(right_col, text="Click 'Alexa tell me a Joke' to start!", fg="#FFFFFF", bg="#386A9B", font=("Roboto", 11), wraplength=270, justify="left", anchor="w")
setup_label.pack(side=TOP, fill=X, pady=(0, 6))
punchline_label = Label(right_col, text="", fg="#FDE047", bg="#386A9B", font=("Roboto", 11, "bold"), wraplength=270, justify="left", anchor="w")
punchline_label.pack(side=TOP, fill=X, pady=(0, 12))

for text, cmd, bg_col, fg_col in [
    ("Alexa tell me a Joke", tell_joke, "#001111", "#FDE047"),
    ("Show Punchline", show_punchline, "#001111", "#FDE047"),
    ("Next Joke", next_joke, "#001111", "#FDE047"),
    ("Menu", open_menu_screen, "#1E293B", "#FFFFFF"),
    ("Quit", main.destroy, "#1E293B", "#FFFFFF"),
]:
    Button(right_col, text=text, fg=fg_col, bg=bg_col, font=("Roboto", 10, "bold"), width=24, pady=5, command=cmd).pack(side=TOP, fill=X, pady=(0, 5))

main.mainloop()