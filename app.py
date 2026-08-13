from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = []


@app.route("/")
def home():
    return render_template("index.html", students=students)


@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form["name"]
    age = request.form["age"]
    grade = request.form["grade"]
    school = request.form["school"]
    email = request.form["email"]

    student = {
        "id": len(students) + 1,
        "name": name,
        "age": age,
        "grade": grade,
        "school": school,
        "email": email
    }

    students.append(student)

    return redirect(url_for("home"))


@app.route("/delete_student/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    global students

    students = [
        student
        for student in students
        if student["id"] != student_id
    ]

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)