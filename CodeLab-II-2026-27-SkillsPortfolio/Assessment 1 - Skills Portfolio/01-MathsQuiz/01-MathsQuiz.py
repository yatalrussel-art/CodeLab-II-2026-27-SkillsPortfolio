# Python Software Foundation - tkinter — Python interface to Tcl/Tk: https://docs.python.org/3/library/tkinter.html
from tkinter import *
import random

# Set up the main window
root = Tk()
root.title("Math Quiz")
root.geometry("460x390")
root.config(bg="#1E293B")

# Quiz state variables
score = 0
question_num = 0
attempt = 1
num1 = 0
num2 = 0
operation = "+"
correct_answer = 0
difficulty = "Easy"


def clear_window():
    # Remove widgets from the window before loading the next screen
    for widget in root.winfo_children():
        widget.destroy()


def create_card():
    # Main card frame with #386A9B background inside
    card = Frame(root, bg="#386A9B", highlightthickness=2, highlightbackground="#93C5FD")
    card.pack(expand=True, fill=BOTH, padx=16, pady=16)
    return card


def displayMenu():
    # Reset score and question counter when opening the menu
    clear_window()
    global score, question_num
    score = 0
    question_num = 0

    card = create_card()

    # Full-width top header banner
    banner_lbl = Label(card, text="MATH QUIZ", fg="#FDE047", bg="#001111", font=("Roboto", 16, "bold"), pady=10)
    banner_lbl.pack(fill=X)

    # Subtitle badge below banner
    subtitle_lbl = Label(card, text="CHOOSE A DIFFICULTY LEVEL", fg="#FDE047", bg="#001111", padx=10, pady=4, font=("Roboto", 10, "bold"))
    subtitle_lbl.pack(pady=(16, 12))

    # Difficulty selection buttons
    easy_btn = Button(card, text="Easy", width=24, fg="#FFFFFF", bg="#15803D", font=("Roboto", 11, "bold"), pady=7, command=lambda: start_quiz("Easy"))
    mod_btn = Button(card, text="Moderate", width=24, fg="#FFFFFF", bg="#D97706", font=("Roboto", 11, "bold"), pady=7, command=lambda: start_quiz("Moderate"))
    adv_btn = Button(card, text="Advanced", width=24, fg="#FFFFFF", bg="#DC2626", font=("Roboto", 11, "bold"), pady=7, command=lambda: start_quiz("Advanced"))

    easy_btn.pack(pady=5)
    mod_btn.pack(pady=5)
    adv_btn.pack(pady=5)


def start_quiz(level):
    # Save selected difficulty and load the first question
    global difficulty
    difficulty = level
    next_question()


def randomInt():
    # Pick random numbers based on difficulty
    if difficulty == "Easy":
        return random.randint(1, 9)
    elif difficulty == "Moderate":
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    # Randomly choose addition or subtraction
    return random.choice(["+", "-"])


def next_question():
    # Show results after 10 questions, otherwise create the next problem
    global question_num, attempt, num1, num2, operation, correct_answer

    if question_num >= 10:
        displayResults()
        return

    question_num += 1
    attempt = 1
    num1 = randomInt()
    num2 = randomInt()
    operation = decideOperation()

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    displayProblem()


def displayProblem():
    # Display banner, top-right menu button, problem, input box, and bottom submit button
    clear_window()
    card = create_card()

    global answer_entry, feedback_label

    # Full-width top header banner
    banner_lbl = Label(card, text=f"MATH QUIZ  |  Q{question_num}/10  |  Score: {score}", fg="#FDE047", bg="#001111", font=("Roboto", 12, "bold"), pady=9)
    banner_lbl.pack(fill=X)

    # Top-right back to menu button
    top_row = Frame(card, bg="#386A9B")
    top_row.pack(fill=X, padx=14, pady=(8, 2))

    diff_lbl = Label(top_row, text=f"Mode: {difficulty}", fg="#E2E8F0", bg="#386A9B", font=("Roboto", 10, "bold"))
    menu_btn = Button(top_row, text="Menu", fg="#FFFFFF", bg="#001111", font=("Roboto", 9, "bold"), padx=10, pady=2, command=displayMenu)

    diff_lbl.pack(side=LEFT)
    menu_btn.pack(side=RIGHT)

    # Question prompt and answer entry in the middle
    problem_lbl = Label(card, text=f"{num1} {operation} {num2} =", fg="#FFFFFF", bg="#386A9B", font=("Roboto", 22, "bold"))
    answer_entry = Entry(card, font=("Roboto", 14, "bold"), justify="center", width=12, bg="#FFFFFF", fg="#000000")
    feedback_label = Label(card, text="", fg="#FFFFFF", bg="#386A9B", font=("Roboto", 10, "bold"))

    problem_lbl.pack(pady=(12, 8))
    answer_entry.pack(pady=6, ipady=3)
    answer_entry.focus()
    # Submit answer when Enter is pressed
    # GeeksforGeeks - Binding function in Tkinter - Python: https://www.geeksforgeeks.org/python/python-binding-function-in-tkinter/
    answer_entry.bind("<Return>", lambda event: isCorrect())
    feedback_label.pack(pady=(6, 4))

    # Primary submit button anchored near the bottom
    submit_btn = Button(card, text="Submit Answer", width=18, fg="#000000", bg="#FDE047", font=("Roboto", 11, "bold"), pady=7, command=isCorrect)
    submit_btn.pack(pady=(8, 16))


# W3Schools - Python Try Except: https://www.w3schools.com/python/python_try_except.asp
def isCorrect():
    # Check user answer, update score, and allow up to two attempts
    global score, attempt, correct_answer

    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        feedback_label.config(text="Please enter a valid number!", fg="#FDE047", bg="#254E75", padx=8, pady=2)
        return

    # TutorialsPoint - after method in Python Tkinter: https://www.tutorialspoint.com/article/after-method-in-python-tkinter
    if user_answer == correct_answer:
        if attempt == 1:
            score += 10
            feedback_label.config(text="Correct! +10 points", fg="#DCFCE7", bg="#15803D", padx=8, pady=2)
        else:
            score += 5
            feedback_label.config(text="Correct on 2nd try! +5 points", fg="#DCFCE7", bg="#15803D", padx=8, pady=2)
        root.after(1000, next_question)
    else:
        if attempt == 1:
            attempt = 2
            answer_entry.delete(0, END)
            feedback_label.config(text="Incorrect. Try again!", fg="#FEF3C7", bg="#B45309", padx=8, pady=2)
        else:
            feedback_label.config(text=f"Wrong! Answer was {correct_answer}", fg="#FEE2E2", bg="#B91C1C", padx=8, pady=2)
            root.after(1500, next_question)


def displayResults():
    # Display final score, rank, and play again / quit options
    clear_window()

    if score >= 90:
        rank = "A+"
        rank_color = "#86EFAC"
    elif score >= 80:
        rank = "A"
        rank_color = "#86EFAC"
    elif score >= 70:
        rank = "B"
        rank_color = "#BAE6FD"
    elif score >= 60:
        rank = "C"
        rank_color = "#FDE047"
    elif score >= 50:
        rank = "D"
        rank_color = "#FDE047"
    else:
        rank = "F"
        rank_color = "#FCA5A5"

    card = create_card()

    banner_lbl = Label(card, text="QUIZ COMPLETE!", fg="#FDE047", bg="#001111", font=("Roboto", 16, "bold"), pady=10)
    score_lbl = Label(card, text=f"Final Score: {score} / 100", fg="#FFFFFF", bg="#386A9B", font=("Roboto", 13, "bold"))
    rank_lbl = Label(card, text=f"Rank: {rank}", fg=rank_color, bg="#386A9B", font=("Roboto", 14, "bold"))
    again_lbl = Label(card, text="Would you like to play again?", fg="#E2E8F0", bg="#386A9B", font=("Roboto", 10))
    replay_btn = Button(card, text="Play Again", width=12, fg="#000000", bg="#FDE047", font=("Roboto", 10, "bold"), pady=6, command=displayMenu)
    quit_btn = Button(card, text="Quit", width=12, fg="#FFFFFF", bg="#001111", font=("Roboto", 10, "bold"), pady=6, command=root.destroy)

    banner_lbl.pack(fill=X)
    score_lbl.pack(pady=(16, 4))
    rank_lbl.pack(pady=(2, 14))
    again_lbl.pack(pady=(0, 10))
    replay_btn.pack(side=LEFT, padx=36, pady=(0, 16))
    quit_btn.pack(side=RIGHT, padx=36, pady=(0, 16))


# Start the quiz menu
displayMenu()
root.mainloop()