import random
import tkinter as tk

# declare variables
score = 0     # total score per quiz
attempts = 0     # attempts per question
question_number = 0     # tracks question user is on
total_questions = 10    # amount of questions per quiz
difficulty = "easy"
num1 = 0     # operator
num2 = 0     # operand
op = "+"     # operation
answer = 0     # correct answer to question
quiz_over = False

# define functions
def switch_to_frame(frame):     # switches frame
    frame.tkraise()

def rng(difficulty):    # rng stands for random number generator
    if difficulty == "easy":
        return random.randint(1, 9), random.randint(1, 9)     # easy returns single digits
    elif difficulty == "medium":
        return random.randint(10, 99), random.randint(10, 99)     # medium returns double digits
    else:     # else works as well because only other option provided is hard
        return random.randint(1000, 9999), random.randint(1000, 9999)     # hard returns triple digits

def operation():     # returns random operation for each question
    return random.choice(["+", "-"])

def check_guess(guess, answer):
    global attempts     # global makes sure changes to attempts within function apply everywhere
    attempts += 1     # adds attempt everytime function is run
    if guess == answer:
        if attempts == 1:     # correct answer on first attempt rewards 10 points
            points = 10
        else:
            points = 5     # correct answer on second attempt rewards 10 points
        return True, points     # returns boolean and points
    else:
        if attempts >= 2:
            return False, 0     # returns 0 points, which skips the question
        return False, None     # returns no points, which allows user to try again

def next_question():
    global num1, num2, op, answer, attempts, question_number
    attempts = 0     # resets attempts every question
    question_number += 1     # increases question number every time it is called
    num1, num2 = rng(difficulty)
    op = operation()
    if op == "+":
        answer = num1 + num2
    else:
        if num1 < num2:     # makes sure answer is not negative
            num1, num2 = num2, num1
        answer = num1 - num2
    question_label.config(text=f"Q{question_number}: {num1} {op} {num2} = ?")
    feedback.config(text="")
    entry.delete(0, tk.END)   # clear answer box for new question
    score_label.config(text=f"Score: {score}")

def start_quiz(chosen):
    global difficulty, score, question_number, quiz_over
    difficulty = chosen     # this difficulty is assigned globally so it can be used in functions like rng
    # resets score, question number, and quiz_over for new quiz
    score = 0
    question_number = 0
    quiz_over = False
    next_question()     # generate and show first question
    switch_to_frame(quizframe)

def finish():     # ends quiz
    global quiz_over
    quiz_over = True
    question_label.config(text=f"Finished! Final score: {score}")     # displays final score
    feedback.config(text="")
    entry.delete(0, tk.END)     #clears entry field

def on_submit():
    global score
    if quiz_over:
        return
    try:
        guess = int(entry.get())
    except ValueError:
        feedback.config(text="Please type a number!")
        return

    correct, points = check_guess(guess, answer)
    if correct:
        score += points     # increases score by amount of points returned by check_guess function
        score_label.config(text=f"Score: {score}")
        if question_number >= total_questions:     # compares question number to total questions
            finish()     # if same, ends quiz
        else:
            next_question()     # if not same, goes next question
    elif points == 0:   # if points return 0, will skip question as there have been more than 2 attempts
        if question_number >= total_questions:
            finish()
        else:
            next_question()
    else:
        feedback.config(text="Wrong! Try again.")     # edits feedback label to inform user they can try again

# Create window
root = tk.Tk()
root.title("Maths Quiz")
root.geometry("600x400")

# First Frame
startframe = tk.Frame(root, bg="white")
startframe.place(x=0, y=0, width=600, height=400)

title_label = tk.Label(startframe, text="Select Difficulty Level",
   font=("Arial", 30, "bold"), bg="black", fg="white")
title_label.place(x=50, y=50, width=500, height=80)

# buttons run command that starts quiz with chosen difficulty
ezbtn = tk.Button(startframe, text="Easy", font=("Arial", 24), bg="lightblue", command=lambda: start_quiz("easy"))
ezbtn.place(x=20, y=200, width=160, height=60)

medbtn = tk.Button(startframe, text="Medium", font=("Arial", 24), bg="lightgreen", command=lambda: start_quiz("medium"))
medbtn.place(x=220, y=200, width=160, height=60)

hardbtn = tk.Button(startframe, text="Hard", font=("Arial", 24), bg="lightcoral", command=lambda: start_quiz("hard"))
hardbtn.place(x=420, y=200, width=160, height=60)

# quiz frame
quizframe = tk.Frame(root, bg="white")
quizframe.place(x=0, y=0, width=600, height=400)

question_label = tk.Label(quizframe, text="", font=("Arial", 30, "bold"), bg="white")
question_label.place(x=50, y=60, width=500, height=60)

score_label = tk.Label(quizframe, text="Score: 0", font=("Arial", 20), bg="white")
score_label.place(x=50, y=140, width=200, height=40)

entry = tk.Entry(quizframe, font=("Arial", 20))
entry.place(x=200, y=200, width=200, height=40)

feedback = tk.Label(quizframe, text="", font=("Arial", 16), bg="white")
feedback.place(x=150, y=260, width=300, height=30)

submit_btn = tk.Button(quizframe, text="Submit", font=("Arial", 20), command=on_submit)
submit_btn.place(x=200, y=310, width=200, height=50)

# starts with startframe
switch_to_frame(startframe)

# run window
root.mainloop()