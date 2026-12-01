from PIL import Image, ImageTk
import tkinter as tk
from tkinter import simpledialog, messagebox

# Variables

error = False
records = []

# Fetch attempt

try:
    with open('Exercise 3 - Student Manager/studentMarks.txt', 'r') as file_handler: # If ran from root folder
        contents = file_handler.readlines()
except FileNotFoundError:
    try:
        with open('studentMarks.txt', 'r') as file_handler:  # If ran from this folder
            contents = file_handler.readlines()
    except FileNotFoundError:
        error = True  # Sets error to true so it can be displayed in the GUI

if not error: # Checks for error so it doesn't cause an error when reading without file loaded
    for line in contents[1:]: # Skips first line which contains number of students
        line = line.strip()  # Gets rid of \n at the end of lines
        parts = line.split(",") # Forms a list by splitting along commas

        record = { # Dictionary was chosen for easier reading
            "id": parts[0],
            "name": parts[1],
            "course1": int(parts[2]),
            "course2": int(parts[3]),
            "course3": int(parts[4]),
            "exam": int(parts[5]),
        }
        records.append(record) #adds a record to records per iteration

# Functions

def average_percentage(records): # calculates average percentage of all students in class
    total_percentage = 0.0
    for record in records:
        overall_percentage = totals(record)[1] # gets overall percentage from totals
        total_percentage += overall_percentage
    average_percentage = total_percentage / len(records)
    return average_percentage

def search(search_term): # used to find a specifc student's records
    for index, record in enumerate(records):
        if record["id"] == search_term.strip() or record["name"].lower() == search_term.lower().strip():
            return index # returns the index so it can be used to pull any value from records
    return -1 # returns -1 to indicate student wasn't found as index can never be found to be negative

def totals(record): # used to find various totals and grades
    total_coursework = record["course1"] + record["course2"] + record["course3"]
    overall_percentage = (total_coursework + record["exam"]) / 160 * 100
    if overall_percentage >= 70:
        grade = "A"
    elif overall_percentage >= 60:
        grade = "B"
    elif overall_percentage >= 50:
        grade = "C"
    elif overall_percentage >= 40:
        grade = "D"
    else:
        grade = "F"
    return total_coursework, overall_percentage, grade

def show_student(record): # used to output record in a format readable to GUI
    total_coursework, overall_percentage, grade = totals(record)
    output(f"\n {record['name']} ({record['id']})\n {total_coursework}/60 | {record['exam']}/100 | {overall_percentage:.1f}% | {grade}")

def sorter(reverse): # sorts records in an order specified in the argument
    sorted_records = sorted(
        records,
        key=lambda record: totals(record)[1], # sorts according to overall percentage
        reverse=reverse
    )
    return sorted_records # returns a sorted list of dictionaries

def show_topbot(spot): # finds highest or lowest scoring student according to argument
    clear_output()
    if spot == "top":
        sorted_records = sorter(True)  # descending order
        output("Highest overall mark:")
        show_student(sorted_records[0]) # first record is highest
    elif spot == "bot":
        sorted_records = sorter(False)  # ascending order
        output("Lowest overall mark:")
        show_student(sorted_records[0]) # first record is lowest

def view_all(): # displays every record in records, amount of students, and average percentage
    clear_output()
    for record in records:
        show_student(record)
    average = average_percentage(records)
    output(f"\nAmount of Students: {len(records)}\nAverage Percentage: {average:.1f}%")

def view_one(): # displays a specific student record
    clear_output()
    search_term = ask("Enter student name or id:")
    index = search(search_term)
    if index == -1:
        messagebox.showwarning("Student Manager", "Student not found")
    else:
        show_student(records[index])

def sort_records(reverse): # displays sorted records
    clear_output()
    for record in sorter(reverse):
        show_student(record)

def namecheck(name): # checks if name is valid
    if not name:
        messagebox.showwarning("Invalid input", "Name cannot be empty")
        return None # returning none makes sure window stays open on invalid input
    return name

def idcheck(id, current_id=None): # checks if id is valid
    if not id.isdigit():
        messagebox.showwarning("Invalid input", "ID must contain numbers only")
        return None
    elif len(id) != 4:
        messagebox.showwarning("Invalid input", "ID needs 4 values")
        return None
    elif id != current_id and any(record["id"] == id for record in records):
        messagebox.showwarning("Invalid input", "ID needs to be unique")
        return None
    return id

def coursecheck(coursemark): # checks if course mark is valid
    try:
        coursemark = int(coursemark)
        if coursemark > 20:
            messagebox.showwarning("Invalid input", "Course marks can't be greater than 20")
            return None
        elif coursemark < 0:
            messagebox.showwarning("Invalid input", "Course marks can't be less than 0")
            return None
        return coursemark
    except ValueError:
        messagebox.showwarning("Invalid input", "Course marks must be a number")
        return None

def examcheck(exam): # checks if exam mark is valid
    try:
        exam = int(exam)
        if exam > 100:
            messagebox.showwarning("Invalid input", "Exam marks can't be greater than 100")
            return None
        elif exam < 0:
            messagebox.showwarning("Invalid input", "Exam marks can't be less than 0")
            return None
        return exam
    except ValueError:
        messagebox.showwarning("Invalid input", "Exam mark must be a number")
        return None

# Add and Update share one form window: opened with no student it adds a new
# record, opened with an existing student it comes pre-filled and updates it.

def open_form(student=None, index=None): # opens form window for adding or updating student record
    form = tk.Toplevel(root)
    form.title("Add Student" if student is None else f"Update {student['name']}") # if student is None then adds new student if not then updates student
    form.resizable(0, 0)
    form.grab_set()  # blocks the main window until this form is closed

    fields = [
        ("Name", "name"), # first variable is label, second variable is key in dictionary
        ("Student ID (4 digits)", "id"),
        ("Course Mark 1 (out of 20)", "course1"),
        ("Course Mark 2 (out of 20)", "course2"),
        ("Course Mark 3 (out of 20)", "course3"),
        ("Exam Mark (out of 100)", "exam"),
    ]

    entries = {}
    for row, (label, key) in enumerate(fields): # creates a label and entry pair for each field
        lbl = tk.Label(form, text=label)
        lbl.grid(row=row, column=0, sticky="w", padx=10, pady=5)
        entry = tk.Entry(form, width=25)
        entry.grid(row=row, column=1, padx=10, pady=5)
        entries[key] = entry

    if student is not None:
        for key, entry in entries.items():
            entry.insert(0, str(student[key]))

    def submit(): # checks all inputs before adding or updating
        values = {key: entry.get().strip() for key, entry in entries.items()}

        checked_name = namecheck(values["name"])
        if checked_name is None:
            return
        checked_id = idcheck(values["id"], current_id=(student["id"] if student is not None else None))
        if checked_id is None:
            return
        checked_marks = {}
        for key in ("course1", "course2", "course3"):
            checked_marks[key] = coursecheck(values[key])
            if checked_marks[key] is None:
                return
        checked_exam = examcheck(values["exam"])
        if checked_exam is None:
            return

        new_record = {
            "id": checked_id,
            "name": checked_name,
            "course1": checked_marks["course1"],
            "course2": checked_marks["course2"],
            "course3": checked_marks["course3"],
            "exam": checked_exam,
        }

        if student is None: # adds new student
            records.append(new_record)
            output(f"Student {new_record['name']} ({new_record['id']}) added.")
        else: # updates existing student
            records[index] = new_record
            output(f"Record for {new_record['name']} ({new_record['id']}) updated.")
        commit()
        form.destroy()

    def cancel(): # closes window without saving anything
        form.destroy()

    submit_btn = tk.Button(form, text="Submit", width=10, command=submit)
    submit_btn.grid(row=len(fields), column=0, padx=10, pady=10)
    cancel_btn = tk.Button(form, text="Cancel", width=10, command=cancel)
    cancel_btn.grid(row=len(fields), column=1, padx=10, pady=10)

    form.bind("<Return>", lambda event: submit())  # Enter key submits too
    entries["name"].focus_set()

def update_student(): # opens pre-filled form for updating student record
    search_term = ask("Enter student name or id to update:")
    index = search(search_term)
    if index == -1:
        messagebox.showwarning("Student Manager", "Student not found")
        return
    open_form(records[index], index)

def remove_student(): # removes student record after searching for it
    search_term = ask("Enter student name or id:")
    index = search(search_term)
    if index == -1:
        messagebox.showwarning("Student Manager", "Student not found")
        return
    records.pop(index)
    output("Student removed.")
    commit()

def commit(): # saves records to studentMarks.txt
    paths = ['Exercise 3 - Student Manager/studentMarks.txt', 'studentMarks.txt']
    for path in paths:
        try:
            with open(path, 'w') as file_handler:
                file_handler.write(str(len(records)) + "\n")
                for record in records:
                    file_handler.write(f"{record['id']},{record['name']},{record['course1']},{record['course2']},{record['course3']},{record['exam']}\n")
            output("Records saved.")
            return
        except FileNotFoundError:
            continue
    messagebox.showerror("Student Manager", "Unable to save student records.")

# GUI functions

def output(text): # writes text to output box
    output_box.config(state="normal")
    output_box.insert(tk.END, text + "\n")
    output_box.see(tk.END)  # unfortunately scrolls to bottom due to how tkinter text widget works
    output_box.config(state="disabled")

def clear_output(): # clears output box
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")

def ask(prompt): # asks user for input
    answer = simpledialog.askstring("Student Manager", prompt)
    if answer is None:  # if user presses cancel
        return ""
    return answer.strip()

# GUI

root = tk.Tk()
root.geometry('820x600')
root.resizable(0, 0)
root.title('Student Manager')
try: # tries to fetch ico file
    root.iconbitmap('Exercise 3 - Student Manager/bsulogo.ico') # If ran from root folder
except tk.TclError:
    try:
        root.iconbitmap('bsulogo.ico')  # If ran from this folder
    except tk.TclError:
        pass  # if .ico file can't be found will continue anyway

# Menu Frame
options_frame = tk.Frame(root, bg='#234567')
options_frame.pack(side=tk.LEFT)
options_frame.pack_propagate(False)
options_frame.configure(width=120, height=600)

sidebar_title = tk.Label(options_frame, text='Menu', font=('Bold', 18), fg='#ffffff', bg='#234567')
sidebar_title.place(x=0, y=10, width=120)

# Menu button list
menu_items = [
    ('View All', view_all),
    ('Find Student', view_one),
    ('Highest', lambda: show_topbot("top")), # lambda is used where function needs argument
    ('Lowest', lambda: show_topbot("bot")),
    ('Sort High-Low', lambda: sort_records(False)),
    ('Sort Low-High', lambda: sort_records(True)),
    ('Add', open_form),
    ('Update', update_student), 
    ('Delete', remove_student),
]

# Menu button creator
btn_y = 50 # y coordinate is stated to be iterated on so buttons don't overlap
for label, command in menu_items:
    btn = tk.Button(options_frame, text=label, font=('Bold', 12), fg='#ffffff', bg='#234567', bd=0,
                    anchor='w', command=command)
    btn.place(x=10, y=btn_y)
    btn_y += 45

quit_btn = tk.Button(options_frame, text='Quit', font=('Bold', 12), fg='#ffffff', bg='#a93226',
                     activebackground='#922b21', activeforeground='#ffffff', bd=4, relief=tk.RAISED,
                     command=root.destroy)
quit_btn.place(x=10, y=540, width=100, height=40)

# Main frame that displays the results
main_frame = tk.Frame(root, highlightbackground='black', highlightthickness=2, bg='#22263d')
main_frame.pack(side=tk.LEFT)
main_frame.pack_propagate(False)
main_frame.configure(width=700, height=600)

try: # tries to fetch banner image
    img = ImageTk.PhotoImage(Image.open('Exercise 3 - Student Manager/BSUBanner.png')) # If ran from root folder
except tk.TclError:
    try:
        img = ImageTk.PhotoImage(Image.open('BSUBanner.png')) # If ran from this folder
    except tk.TclError:
        pass  # if .png file can't be found will continue anyway
imgLabel = tk.Label(root, image=img, bd=0, highlightthickness=0)
imgLabel.place(x=122,y=5)

lb = tk.Label(root, text='Student Manager', font=('Bold', 25), bg='#22263d', fg='#ffffff')
lb.place(x=375, y=35, width=400, height=50)
lb.lift()

# Output box
output_box = tk.Text(main_frame, font=('Consolas', 11), bg='#ffffff', fg='#000000', wrap='word')
output_box.pack(fill='both', expand=True, padx=10, pady=(115, 10))
output_box.config(state='disabled')  # read-only for the user

# error is handled after GUI so it can edit GUI elements
if error:
    output("Could not find studentMarks.txt. Check the file location and restart the program.")
else:
    output(f"Loaded {len(records)} student records. Choose an option from the menu.")

# Run window
root.mainloop()