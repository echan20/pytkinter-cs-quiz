from tkinter import Tk
from config import quiz_questions
from pages import render_finished_page, render_question_page, render_results_page

points = 0
question_index = 0
correct_answer = None

def next_question(window: Tk):
    global question_index

    question_index += 1
    if question_index < len(quiz_questions):
        start_question(window)
    else:
        render_finished_page(window)

def restart_quiz(window: Tk):
    global question_index
    global points

    question_index = 0
    points = 0
    
    start_question(window)

def answer_clicked(window: Tk, answer: str):
    global correct_answer
    global question_index

    is_correct = answer == correct_answer
    if is_correct:
        global points
        points += 1
        print(f"Correct answer")
    else:
        print(f"Wrong answer")

    render_results_page(window, is_correct, correct_answer)

def start_question(window: Tk):
    global question_index
    global correct_answer

    q = quiz_questions[question_index]
    question = q.get("question")
    answers = q.get("answers")

    correct_answer_index = q.get("correctAnswerIndex")
    correct_answer = answers[correct_answer_index]

    render_question_page(window, question, answers, question_index, len(quiz_questions))

def get_points():
    global points
    return points