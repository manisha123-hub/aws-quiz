
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db_connection, create_tables

app = Flask(__name__)

# Secret key used to secure login sessions
app.secret_key = "change-this-to-a-random-secret-key"

# Create database tables if they do not exist
create_tables()


# Home page
@app.route("/")
def home():

    if "user_id" in session:
        return redirect(url_for("dashboard"))

    return redirect(url_for("login"))


# Registration page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = get_db_connection()

        try:
            conn.execute("""
                INSERT INTO users (username, email, password)
                VALUES (?, ?, ?)
            """, (username, email, hashed_password))

            conn.commit()

            flash("Registration successful! Please log in.")

            return redirect(url_for("login"))

        except Exception:
            flash("This email may already be registered.")

        finally:
            conn.close()

    return render_template("register.html")


# Login page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute("""
            SELECT * FROM users WHERE email = ?
        """, (email,)).fetchone()

        conn.close()

        if user and check_password_hash(user["password"], password):

            session["user_id"] = user["id"]
            session["username"] = user["username"]

            return redirect(url_for("dashboard"))

        flash("Invalid email or password.")

    return render_template("login.html")


# Dashboard page
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    question_count = conn.execute("""
        SELECT COUNT(*) FROM questions
    """).fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        username=session["username"],
        question_count=question_count
    )


# Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# Start quiz
@app.route("/quiz")
def quiz():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    questions = conn.execute("""
        SELECT id, question, option_a, option_b, option_c, option_d
        FROM questions
        ORDER BY RANDOM()
        LIMIT 5
    """).fetchall()

    conn.close()

    return render_template(
        "quiz.html",
        questions=questions
    )


# Submit quiz and calculate results
@app.route("/submit-quiz", methods=["POST"])
def submit_quiz():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    # Get submitted question IDs
    question_ids = [
        int(key.replace("question_", ""))
        for key in request.form
        if key.startswith("question_")
    ]

    if not question_ids:
        conn.close()
        return "No answers submitted. Please try again."

    # Get correct answers and explanations from database
    questions = conn.execute(
        """
        SELECT id, correct_answer, explanation
        FROM questions
        WHERE id IN ({})
        """.format(",".join("?" for _ in question_ids)),
        question_ids
    ).fetchall()

    score = 0
    total = 0
    results = []

    # Check submitted answers
    for q in questions:

        selected = request.form.get(f"question_{q['id']}")

        if selected:

            total += 1

            is_correct = selected == q["correct_answer"]

            if is_correct:
                score += 1

            results.append({
                "selected": selected,
                "correct": q["correct_answer"],
                "is_correct": is_correct,
                "explanation": q["explanation"]
            })

    # Calculate percentage
    percentage = (score / total * 100) if total else 0

    conn.close()

    return render_template(
        "result.html",
        score=score,
        total=total,
        percentage=percentage,
        results=results
    )


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)

