from flask import Flask, render_template, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        student_id = request.form.get("id")
        department = request.form.get("department")
        university = request.form.get("university")
        level = request.form.get("level")
        
        return render_template(
            "index.html",
            name=name,
            id=student_id,
            department=department,
            university=university,
            level=level
        )

    return render_template("index.html")

if __name__ == "_main_":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
