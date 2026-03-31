from flask import Flask, render_template, request, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "mysecretkey"

FILE_NAME = "users.json"

# Load users
def load_users():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return {}

# Save users
def save_users(users):
    with open(FILE_NAME, "w") as f:
        json.dump(users, f, indent=4)


@app.route("/")
def main():
    return redirect(url_for("login"))


# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():
    users = load_users()

    if request.method == "POST":
        username = request.form["username"]

        if username in users:
            return render_template("register.html", msg="Username already exists!")

        users[username] = {
            "password": request.form["password"],
            "email": request.form["email"],
            "organisation": request.form["organisation"],
            "address": request.form["address"],
            "city": request.form["city"],
            "state": request.form["state"],
            "country": request.form["country"],
            "postal": request.form["postal"]
        }

        save_users(users)
        return redirect(url_for("login"))

    return render_template("register.html", msg="")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():
    users = load_users()

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username]["password"] == password:
            session["user"] = username
            return redirect(url_for("home"))
        else:
            return render_template("login.html", msg="Invalid Username or Password!")

    return render_template("login.html", msg="")


# Home Page
@app.route("/home")
def home():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("home.html", user=session["user"])


# Display Page
@app.route("/display")
def display():
    if "user" not in session:
        return redirect(url_for("login"))

    users = load_users()
    username = session["user"]
    user_data = users[username]

    return render_template("display.html", username=username, data=user_data)


# Update Page
@app.route("/update", methods=["GET", "POST"])
def update():
    if "user" not in session:
        return redirect(url_for("login"))

    users = load_users()
    username = session["user"]

    if request.method == "POST":
        users[username]["email"] = request.form["email"]
        users[username]["organisation"] = request.form["organisation"]
        users[username]["address"] = request.form["address"]
        users[username]["city"] = request.form["city"]
        users[username]["state"] = request.form["state"]
        users[username]["country"] = request.form["country"]
        users[username]["postal"] = request.form["postal"]

        save_users(users)
        return redirect(url_for("display"))

    return render_template("update.html", username=username, data=users[username])


# Logout Page
@app.route("/logout")
def logout():
    session.pop("user", None)
    return render_template("logout.html")


if __name__ == "__main__":
    app.run(debug=True)