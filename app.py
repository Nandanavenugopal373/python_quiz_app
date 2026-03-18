from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {"question": "Which data type is used to store multiple items in a single variable?", "options": ["List","Integer","Float","Boolean"], "answer": "List"},
    {"question": "Which keyword is used for decision making in Python?", "options": ["loop","if","decide","case"], "answer": "if"},
    {"question": "Which data structure stores key-value pairs?", "options": ["List","Tuple","Dictionary","Set"], "answer": "Dictionary"},
    {"question": "What will be the output?\nprint(2 * 3 + 4)", "options": ["10","14","12","24"], "answer": "10"},
    {"question": "Which keyword is used to exit a loop?", "options": ["stop","exir","break","end"], "answer": "break"}
]

user_answers = {}

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/solutions')
def solutions():
    return render_template("solutions.html", questions=questions)

@app.route('/quiz', methods=["GET","POST"])
def quiz():

    global user_answers

    if request.method == "GET":
        user_answers = {}

    q_index = int(request.form.get("q_index", 0))
    action = request.form.get("action")
    selected_answer = request.form.get("answer")

    if selected_answer:
        user_answers[q_index] = selected_answer

    if request.method == "POST":

        if action == "next":
            q_index += 1

        elif action == "prev":
            q_index -= 1

        elif action == "submit":

            score = 0
            for i, q in enumerate(questions):
                if user_answers.get(i) == q["answer"]:
                    score += 1

            return render_template("result.html", score=score, total=len(questions))

    return render_template(
        "quiz.html",
        question=questions[q_index],
        q_index=q_index,
        total_questions=len(questions),
        selected_answer=user_answers.get(q_index)
    )


if __name__ == "__main__":
    app.run(debug=True)