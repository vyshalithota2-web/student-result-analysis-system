from flask import Flask, request, jsonify
from pathlib import Path

frontend = Path(__file__).resolve().parent.parent / "frontend"

app = Flask(
    __name__,
    static_folder=str(frontend),
    static_url_path=""
)

@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    data = request.get_json(silent=True) or {}

    name = str(data.get("name", "")).strip()
    marks = data.get("marks", [])

    if not name or not isinstance(marks, list):
        return jsonify({"error": "Invalid student details"}), 400

    if len(marks) != 5 or any(
        type(m) not in (int, float) or not 0 <= m <= 100
        for m in marks
    ):
        return jsonify({"error": "Enter five valid marks"}), 400

    total = sum(marks)
    percentage = total / 5

    if any(mark < 35 for mark in marks):
        status = "Fail"
        grade = "F"
    else:
        status = "Pass"

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "D"

    return jsonify({
        "name": name,
        "total": total,
        "percentage": round(percentage, 2),
        "grade": grade,
        "status": status
    })


if __name__ == "__main__":
    app.run(debug=True)