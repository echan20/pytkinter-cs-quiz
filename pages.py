from tkinter import Button, Frame, Label, Tk
import random

def clear_window(window: Tk):
    for widget in window.winfo_children():
        widget.destroy()

def render_question_page(window: Tk, question: str, answers: list, question_index: int, total_questions: int):
    from core import get_points

    clear_window(window)

    title_label = Label(window, text=f"Question {question_index + 1} of {total_questions}", font=("Arial", 18, "bold"))
    title_label.pack()

    label = Label(window, text=question)
    label.pack()

    frame = Frame(window)
    frame.pack()

    answer_num = 1
    random.shuffle(answers)
    for answer in answers:
        answer_num += 1
        
        def clicked(current_answer=answer):
            from core import answer_clicked
            answer_clicked(window, current_answer)

        answer_button = Button(frame, text=answer, command=clicked)
        answer_button.grid(row=answer_num // 2, column=answer_num % 2)

    points_label = Label(window, text=f"Points: {get_points()}")
    points_label.pack()

def render_results_page(window: Tk, is_correct: bool, correct_answer: str):
    from core import get_points, next_question

    clear_window(window)

    title_label = Label(window, text=f"Question Result", font=("Arial", 18, "bold"))
    title_label.pack()

    label = Label(window, text=f"You {'got' if is_correct else 'did not get'} the correct answer")
    label.pack()

    if not is_correct:
        label = Label(window, text=f"The correct answer was: {correct_answer}")
        label.pack()

    points_label = Label(window, text=f"Points: {get_points()}")
    points_label.pack()

    button = Button(window, text="Next", command=lambda: next_question(window))
    button.pack()

def render_finished_page(window: Tk):
    from core import get_points, restart_quiz

    clear_window(window)

    title_label = Label(window, text=f"Quiz Finished", font=("Arial", 18, "bold"))
    title_label.pack()

    label = Label(window, text=f"You got {get_points()} points!")
    label.pack()

    button = Button(window, text="Restart", command=lambda: restart_quiz(window))
    button.pack()