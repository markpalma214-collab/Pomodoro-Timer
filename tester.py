import random

questions = [
    "What is 2 + 2?",
    "What is the capital of Japan?",
    "What does CPU stand for?",
    "Who wrote Romeo and Juliet?",
    "What is the chemical symbol for gold?",
    "What is Newton's First Law?",
    "What is the largest planet?",
    "What is the speed of light?",
    "What language is spoken in Brazil?",
    "What is the square root of 144?"
]


limitby5 = random.sample(questions, 5)

for questions in limitby5:
    user_input = input(questions)
    