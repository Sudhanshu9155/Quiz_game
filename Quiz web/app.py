from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Sample quiz questions
questions = [
    {
        "question": "What is the output of 2 + 3 * 5?",
        "options": ["25", "17", "10", "15"],
        "answer": "17"
    },
    {
        "question": "Which of the following is a mutable data type in Python?",
        "options": ["Tuple", "String", "List", "Set"],
        "answer": "List"
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": ["function", "class", "define", "object"],
        "answer": "class"
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".py", ".pyt", ".pt", ".python"],
        "answer": ".py"
    },
    {
        "question": "Which function is used to get user input in Python?",
        "options": ["get()", "input()", "read()", "scan()"],
        "answer": "input()"
    },
    {
        "question": "Which of the following is used to define a block of code in Python?",
        "options": ["Curly braces {}", "Parentheses ()", "Indentation", "Square brackets []"],
        "answer": "Indentation"
    },
    {
        "question": "What will be the output of len('Python')?",
        "options": ["5", "6", "7", "Error"],
        "answer": "6"
    },
    {
        "question": "Which operator is used for floor division in Python?",
        "options": ["/", "//", "%", "**"],
        "answer": "//"
    },
    {
        "question": "Which of the following statements is true about Python?",
        "options": [
            "Python is a compiled language",
            "Python is a low-level language",
            "Python is an interpreted language",
            "Python cannot handle exceptions"
        ],
        "answer": "Python is an interpreted language"
    },
    {
        "question": "Which module in Python supports regular expressions?",
        "options": ["regex", "pyregex", "re", "regexp"],
        "answer": "re"
    }
]

@app.route('/')
def quiz():
    random.shuffle(questions)
    return render_template('quiz.html', questions=questions)

@app.route('/submit', methods=['POST'])
def submit():
    score = 0
    user_answers = []

    for i in range(len(questions)):
        user_answer = request.form.get(f'q{i}')
        correct_answer = questions[i]['answer']
        user_answers.append({
            "question": questions[i]['question'],
            "your_answer": user_answer,
            "correct_answer": correct_answer,
            "is_correct": user_answer == correct_answer
        })
        if user_answer == correct_answer:
            score += 1

    return render_template(
        'result.html',
        score=score,
        total=len(questions),
        user_answers=user_answers
    )

if __name__ == '__main__':
    app.run(debug=True)
