# Python Software Foundation - tkinter — Python interface to Tcl/Tk: https://docs.python.org/3/library/tkinter.html
from tkinter import *
import os

# Main window setup
root = Tk()
root.title("Student Marks Manager")
root.geometry("900x500")
root.config(bg="#d9e6ec")

# Base path of this script's folder
# W3Schools - Python os Module: https://www.w3schools.com/python/module_os.asp
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Top title banner
Label(root, text="Student Marks Manager", bg="#0000ff", fg="#fde047", font=("tahoma", 18, "bold"), relief="ridge", bd=3).place(x=10, y=10, width=880, height=55)

# Left panel for inputs and action buttons
left = Frame(root, bg="#d9e6ec", relief="groove", bd=3)
left.place(x=10, y=75, width=265, height=415)
Label(left, text="Enter details", bg="#d9e6ec", font=("tahoma", 11, "bold")).place(x=12, y=10)

# Student input fields
Label(left, text="Name", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=45)
e_name = Entry(left, font=("tahoma", 10))
e_name.place(x=115, y=45, width=130, height=24)

Label(left, text="Number", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=78)
e_num = Entry(left, font=("tahoma", 10))
e_num.place(x=115, y=78, width=130, height=24)

Label(left, text="Mark 1", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=111)
e_m1 = Entry(left, font=("tahoma", 10))
e_m1.place(x=115, y=111, width=130, height=24)

Label(left, text="Mark 2", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=144)
e_m2 = Entry(left, font=("tahoma", 10))
e_m2.place(x=115, y=144, width=130, height=24)

Label(left, text="Mark 3", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=177)
e_m3 = Entry(left, font=("tahoma", 10))
e_m3.place(x=115, y=177, width=130, height=24)

Label(left, text="Exam", bg="#d9e6ec", font=("tahoma", 10)).place(x=15, y=210)
e_exam = Entry(left, font=("tahoma", 10))
e_exam.place(x=115, y=210, width=130, height=24)

# Right panel for search, View All, and output display
right = Frame(root, bg="#d9e6ec", relief="groove", bd=3)
right.place(x=285, y=75, width=605, height=415)

bar = Frame(right, bg="#d9e6ec", relief="ridge", bd=2)
bar.place(x=10, y=10, width=583, height=50)
Label(bar, text="Search", bg="#d9e6ec", font=("tahoma", 10)).place(x=12, y=13)
e_search = Entry(bar, font=("tahoma", 10))
e_search.place(x=65, y=12, width=200, height=25)

l_output = Label(right, text="Select an option to view student data.", bg="#ffffff", fg="#000000", font=("Courier", 8), justify=LEFT, anchor="nw", relief="sunken", bd=2, padx=8, pady=8)
l_output.place(x=10, y=70, width=583, height=332)

sort_asc = True
TABLE_HEADER = "Name               | Number | Coursework  | Exam         | %       | Grade\n" + ("-" * 78) + "\n"


def get_marks_file():
    # Path to studentMarks.txt inside script folder
    return os.path.join(BASE_DIR, "studentMarks.txt")


# W3Schools - Python File Open: https://www.w3schools.com/python/python_file_open.asp
def load_students():
    # Load student records from studentMarks.txt
    students = []
    file = open(get_marks_file(), "r")
    lines = file.readlines()
    file.close()
    count = int(lines[0].strip())
    for i in range(1, count + 1):
        parts = lines[i].strip().split(",")
        if len(parts) == 6:
            students.append({
                "number": parts[0].strip(),
                "name": parts[1].strip(),
                "m1": int(parts[2].strip()),
                "m2": int(parts[3].strip()),
                "m3": int(parts[4].strip()),
                "exam": int(parts[5].strip())
            })
    return students


# W3Schools - Python File Write: https://www.w3schools.com/python/python_file_write.asp
def save_students(students):
    # Write updated student records back to studentMarks.txt
    file = open(get_marks_file(), "w")
    file.write(str(len(students)) + "\n")
    for s in students:
        file.write(s["number"] + "," + s["name"] + "," + str(s["m1"]) + "," + str(s["m2"]) + "," + str(s["m3"]) + "," + str(s["exam"]) + "\n")
    file.close()


def calculate_stats(s):
    # Compute coursework total, percentage, and grade
    cw = s["m1"] + s["m2"] + s["m3"]
    pct = ((cw + s["exam"]) / 160) * 100
    if pct >= 70:
        grade = "A"
    elif pct >= 60:
        grade = "B"
    elif pct >= 50:
        grade = "C"
    elif pct >= 40:
        grade = "D"
    else:
        grade = "F"
    return cw, pct, grade


def format_row(s):
    # Format one aligned table row
    cw, pct, grade = calculate_stats(s)
    name = s["name"][0:18]
    name = name + (" " * (18 - len(name)))
    num = s["number"][0:6] + (" " * (6 - len(s["number"][0:6])))
    cw_txt = "CW:" + str(cw) + "/60"
    cw_txt = cw_txt + (" " * (11 - len(cw_txt)))
    ex_txt = "Ex:" + str(s["exam"]) + "/100"
    ex_txt = ex_txt + (" " * (12 - len(ex_txt)))
    pct_txt = str(round(pct, 1)) + "%"
    pct_txt = pct_txt + (" " * (7 - len(pct_txt)))
    return name + " | " + num + " | " + cw_txt + " | " + ex_txt + " | " + pct_txt + " | " + grade


def format_card(s):
    # Format full details for a single student
    cw, pct, grade = calculate_stats(s)
    return (
        "Name: " + s["name"] + "\n"
        "Student Number: " + s["number"] + "\n"
        "Coursework Total: " + str(cw) + "/60\n"
        "Exam Mark: " + str(s["exam"]) + "/100\n"
        "Percentage: " + str(round(pct, 1)) + "%\n"
        "Grade: " + grade
    )


def view_all():
    # Show all students plus total count and class average
    students = load_students()
    text = TABLE_HEADER
    total_pct = 0
    for s in students:
        cw, pct, grade = calculate_stats(s)
        text = text + format_row(s) + "\n"
        total_pct = total_pct + pct
    avg = total_pct / len(students)
    text = text + ("-" * 78) + "\nStudents: " + str(len(students)) + " | Average: " + str(round(avg, 1)) + "%"
    l_output.configure(text=text)


def view_individual():
    # Find one student by name or student number
    q = e_search.get().strip().lower()
    for s in load_students():
        if q != "" and (q in s["name"].lower() or q == s["number"].lower()):
            l_output.configure(text=format_card(s))
            return
    l_output.configure(text="No matching student found.")


def show_extreme(high):
    # Show highest or lowest total score
    students = load_students()
    best = students[0]
    for s in students:
        t_new = s["m1"] + s["m2"] + s["m3"] + s["exam"]
        t_best = best["m1"] + best["m2"] + best["m3"] + best["exam"]
        if (high and t_new > t_best) or (not high and t_new < t_best):
            best = s
    label = "HIGHEST SCORE:\n\n" if high else "LOWEST SCORE:\n\n"
    l_output.configure(text=label + format_card(best))


def sort_records():
    # Sort records by total score, toggling ascending/descending
    global sort_asc
    students = load_students()
    for i in range(len(students)):
        for j in range(len(students) - 1):
            t1 = students[j]["m1"] + students[j]["m2"] + students[j]["m3"] + students[j]["exam"]
            t2 = students[j + 1]["m1"] + students[j + 1]["m2"] + students[j + 1]["m3"] + students[j + 1]["exam"]
            if (sort_asc and t1 > t2) or (not sort_asc and t1 < t2):
                students[j], students[j + 1] = students[j + 1], students[j]
    sort_asc = not sort_asc
    text = TABLE_HEADER
    for s in students:
        text = text + format_row(s) + "\n"
    l_output.configure(text=text)


def clear_boxes():
    # Clear input boxes
    for box in (e_name, e_num, e_m1, e_m2, e_m3, e_exam):
        box.delete(0, END)


def add_record():
    # Add a new student and save
    students = load_students()
    students.append({
        "number": e_num.get().strip(),
        "name": e_name.get().strip(),
        "m1": int(e_m1.get()),
        "m2": int(e_m2.get()),
        "m3": int(e_m3.get()),
        "exam": int(e_exam.get())
    })
    save_students(students)
    clear_boxes()
    l_output.configure(text="Student added.")


def delete_record():
    # Delete a matching student and save
    q = e_search.get().strip().lower() or e_num.get().strip().lower()
    students = load_students()
    for s in students:
        if q != "" and (q in s["name"].lower() or q == s["number"].lower()):
            students.remove(s)
            save_students(students)
            l_output.configure(text="Student deleted.")
            return
    l_output.configure(text="Student not found.")


def update_record():
    # Update non-empty fields for a matching student and save
    q = e_search.get().strip().lower() or e_num.get().strip().lower()
    students = load_students()
    for s in students:
        if q != "" and (q in s["name"].lower() or q == s["number"].lower()):
            if e_name.get().strip() != "":
                s["name"] = e_name.get().strip()
            if e_num.get().strip() != "":
                s["number"] = e_num.get().strip()
            if e_m1.get().strip() != "":
                s["m1"] = int(e_m1.get())
            if e_m2.get().strip() != "":
                s["m2"] = int(e_m2.get())
            if e_m3.get().strip() != "":
                s["m3"] = int(e_m3.get())
            if e_exam.get().strip() != "":
                s["exam"] = int(e_exam.get())
            save_students(students)
            clear_boxes()
            l_output.configure(text="UPDATED:\n\n" + format_card(s))
            return
    l_output.configure(text="Student not found.")


# Left panel buttons
Button(left, text="Add", font=("tahoma", 10), bg="#eef6f9", command=add_record).place(x=15, y=248, width=110, height=30)
Button(left, text="Delete", font=("tahoma", 10), bg="#eef6f9", command=delete_record).place(x=135, y=248, width=110, height=30)
Button(left, text="Update", font=("tahoma", 10), bg="#eef6f9", command=update_record).place(x=15, y=284, width=110, height=30)
Button(left, text="Clear", font=("tahoma", 10), bg="#eef6f9", command=clear_boxes).place(x=135, y=284, width=110, height=30)
Button(left, text="Highest", font=("tahoma", 9), bg="#eef6f9", command=lambda: show_extreme(True)).place(x=15, y=320, width=110, height=28)
Button(left, text="Lowest", font=("tahoma", 9), bg="#eef6f9", command=lambda: show_extreme(False)).place(x=135, y=320, width=110, height=28)
Button(left, text="Sort", font=("tahoma", 9), bg="#eef6f9", command=sort_records).place(x=15, y=354, width=230, height=28)

# Right panel buttons
Button(bar, text="Search", font=("tahoma", 10), bg="#eef6f9", command=view_individual).place(x=280, y=10, width=140, height=28)
Button(bar, text="View All", font=("tahoma", 10), bg="#eef6f9", command=view_all).place(x=430, y=10, width=140, height=28)

root.mainloop()