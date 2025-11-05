import random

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

random.shuffle(questions)

score = 0  

print("🎯 Welcome to the Python Quiz Game! 🎯")
print("You’ll get 1 point for each correct answer.\n")

for i, q in enumerate(questions, 1):
    print(f"Q{i}: {q['question']}")
    for idx, option in enumerate(q['options'], 1):
        print(f"  {idx}. {option}")

    while True:
        try:
            choice = int(input("Enter your choice (1-4): "))
            if 1 <= choice <= 4:
                break
            else:
                print("❌ Please enter a number between 1 and 4.")
        except ValueError:
            print("❌ Invalid input. Please enter a number.")

    selected_option = q['options'][choice - 1]
    if selected_option == q['answer']:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! The correct answer is: {q['answer']}\n")

# Final Score
print("🧾 Quiz Completed!")
print(f"Your Final Score: {score} / {len(questions)}")
print("👏 Thanks for playing!\n")
