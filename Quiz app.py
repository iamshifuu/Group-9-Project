import tkinter as tk
from tkinter import messagebox

questions = [
    {"question": "What is the capital of France?", "options": ["Berlin", "Madrid", "Paris", "Rome"], "answer": "Paris"},
    {"question": "Which planet is closest to the Sun?", "options": ["Venus", "Earth", "Mercury", "Mars"], "answer": "Mercury"},
    {"question": "What is 12 x 12?", "options": ["124", "144", "132", "148"], "answer": "144"},
    {"question": "What is the largest ocean on Earth?", "options": ["Atlantic", "Indian", "Arctic", "Pacific"], "answer": "Pacific"},
    {"question": "How many sides does a hexagon have?", "options": ["5", "7", "8", "6"], "answer": "6"},
]

score = 0
current_question = 0
selected_answer = ""
time_left = 20
timer_running = False

BG = "#f4f1ec"
CARD = "#ffffff"
DARK = "#2c2c2c"
MUTED = "#7a7a7a"
ACCENT = "#3a5a8c"
CORRECT = "#2e7d52"
WRONG = "#b84040"

window = tk.Tk()
window.title("Quiz — Educational Assessment")
window.geometry("560x520")
window.configure(bg=BG)
window.resizable(False, False)


def tick():
    global time_left, timer_running
    if not timer_running:
        return
    time_left -= 1
    timer_label.config(text=f"Time remaining: {time_left}s")
    if time_left <= 5:
        timer_label.config(fg=WRONG)
    if time_left <= 0:
        timer_running = False
        feedback_label.config(text=f"Time's up. The answer was: {questions[current_question]['answer']}", fg=WRONG)
        for btn in buttons:
            btn.config(state="disabled")
        window.after(1200, advance)
    else:
        window.after(1000, tick)


def start_timer():
    global time_left, timer_running
    time_left = 20
    timer_running = True
    timer_label.config(fg=MUTED)
    tick()


def load_question():
    q = questions[current_question]
    progress_label.config(text=f"Question {current_question + 1} of {len(questions)}")
    question_label.config(text=q["question"])
    feedback_label.config(text="")
    for i in range(4):
        buttons[i].config(text=q["options"][i], bg=CARD, fg=DARK, state="normal")
    start_timer()


def check_answer(index):
    global selected_answer, timer_running
    if not timer_running:
        return
    timer_running = False
    chosen = questions[current_question]["options"][index]
    correct = questions[current_question]["answer"]

    for btn in buttons:
        btn.config(state="disabled")

    if chosen == correct:
        global score
        score += 1
        buttons[index].config(bg="#d4edda", fg=CORRECT)
        feedback_label.config(text="Correct.", fg=CORRECT)
    else:
        buttons[index].config(bg="#f8d7da", fg=WRONG)
        feedback_label.config(text=f"Incorrect. The correct answer is: {correct}", fg=WRONG)

    window.after(1200, advance)


def advance():
    global current_question
    current_question += 1
    if current_question < len(questions):
        load_question()
    else:
        show_score()


def show_score():
    for widget in window.winfo_children():
        widget.destroy()

    window.configure(bg=BG)

    tk.Label(window, text="Assessment Complete", font=("Georgia", 20, "bold"),
             bg=BG, fg=DARK).pack(pady=(50, 5))

    tk.Label(window, text="Here is your result", font=("Georgia", 11),
             bg=BG, fg=MUTED).pack()

    frame = tk.Frame(window, bg=CARD, padx=40, pady=30)
    frame.pack(pady=30, padx=50, fill="x")

    tk.Label(frame, text=f"{score} / {len(questions)}", font=("Georgia", 36, "bold"),
             bg=CARD, fg=ACCENT).pack()

    percent = int((score / len(questions)) * 100)
    tk.Label(frame, text=f"{percent}%", font=("Georgia", 14),
             bg=CARD, fg=MUTED).pack(pady=5)

    if percent == 100:
        remark = "Outstanding performance."
    elif percent >= 80:
        remark = "Very good. Well done."
    elif percent >= 60:
        remark = "Satisfactory. Review missed topics."
    else:
        remark = "Needs improvement. Please revise the material."

    tk.Label(frame, text=remark, font=("Georgia", 11, "italic"),
             bg=CARD, fg=DARK).pack(pady=5)

    tk.Button(window, text="Retake Quiz", font=("Georgia", 11),
              bg=ACCENT, fg="white", relief="flat", padx=20, pady=8,
              cursor="hand2", command=restart).pack(pady=5)


def restart():
    global score, current_question, selected_answer
    score = 0
    current_question = 0
    selected_answer = ""
    for widget in window.winfo_children():
        widget.destroy()
    build_ui()
    load_question()


def build_ui():
    global progress_label, question_label, buttons, feedback_label, timer_label

    header = tk.Frame(window, bg=ACCENT, pady=14)
    header.pack(fill="x")
    tk.Label(header, text="Educational Quiz Assessment", font=("Georgia", 13, "bold"),
             bg=ACCENT, fg="white").pack()

    top_bar = tk.Frame(window, bg=BG)
    top_bar.pack(fill="x", padx=30, pady=(12, 0))

    progress_label = tk.Label(top_bar, text="", font=("Georgia", 10),
                              bg=BG, fg=MUTED)
    progress_label.pack(side="left")

    timer_label = tk.Label(top_bar, text="", font=("Georgia", 10),
                           bg=BG, fg=MUTED)
    timer_label.pack(side="right")

    q_frame = tk.Frame(window, bg=CARD, padx=25, pady=20)
    q_frame.pack(fill="x", padx=30, pady=10)

    question_label = tk.Label(q_frame, text="", font=("Georgia", 13),
                              bg=CARD, fg=DARK, wraplength=460, justify="left")
    question_label.pack(anchor="w")

    options_frame = tk.Frame(window, bg=BG)
    options_frame.pack(fill="x", padx=30)

    buttons = []
    for i in range(4):
        btn = tk.Button(options_frame, text="", font=("Georgia", 11),
                        bg=CARD, fg=DARK, relief="solid", bd=1,
                        anchor="w", padx=15, pady=8, cursor="hand2",
                        command=lambda idx=i: check_answer(idx))
        btn.pack(fill="x", pady=4)
        buttons.append(btn)

    feedback_label = tk.Label(window, text="", font=("Georgia", 10, "italic"),
                              bg=BG, fg=MUTED)
    feedback_label.pack(pady=(8, 0))


build_ui()
load_question()
window.mainloop()