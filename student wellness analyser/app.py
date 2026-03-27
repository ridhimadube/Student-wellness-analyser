from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    "Mental exhaustion level?",
    "Sleep quality?",
    "Study motivation?",
    "Procrastination level?",
    "Stress level?",
    "Break frequency?",
    "Academic anxiety?",
    "Concentration level?",
    "Enjoyment of routine?",
    "Tiredness after rest?"
]

@app.route("/", methods=["GET","POST"])
def index():

    result = None
    burnout = None
    productivity = None

    if request.method == "POST":
        score = 0

        for i in range(len(questions)):
            score += int(request.form[f"q{i}"])

        if score <= 15:
            burnout = "Low 😌"
        elif score <= 22:
            burnout = "Moderate 😐"
        else:
            burnout = "High 🚨"

        productivity = 30 - score

        result = {
            "score": score,
            "burnout": burnout,
            "productivity": productivity
        }

    return render_template("index.html", questions=questions, result=result)


if __name__ == "__main__":
    app.run(debug=True)