from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "demo-secret")

DB_PATH = "data/users.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    if "username" in session:
        return redirect(url_for("profile") + f"?id={session.get('user_id')}")
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    msg = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = get_db()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            # Simple session set — NOTE: This intentionally does NOT enforce strong auth.
            session["username"] = user["username"]
            session["user_id"] = user["id"]
            return redirect(url_for("profile") + f"?id={user['id']}")
        else:
            msg = "Invalid credentials"
    return render_template("login.html", msg=msg)

@app.route("/profile")
def profile():
    # ---- INTENTIONALLY VULNERABLE: no authorization check on id ----
    user_id = request.args.get("id")
    if not user_id:
        return "No id provided", 400

    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM users WHERE id = ?", (int(user_id),))
    except Exception:
        conn.close()
        return "Invalid id", 400

    user = cur.fetchone()
    conn.close()

    if not user:
        return "User not found", 404

    # Render profile page
    return render_template("profile.html", user=user)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
