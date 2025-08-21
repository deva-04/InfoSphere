from flask import Flask, render_template, request, redirect, url_for, session, flash
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = "secret_key_123"  

# ------------------------------
# Helper Functions
# ------------------------------

def log_activity(user, action):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("logs.txt", "a") as f:
        f.write(f"{now} | {user} | {action}\n")

def read_news():
    news_list = []
    if os.path.exists("news.txt"):
        with open("news.txt", "r") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 6:
                    news_list.append({
                        "headline": parts[0],
                        "description": parts[1],
                        "author": parts[2],
                        "category": parts[3],
                        "date": parts[4],
                        "location": parts[5]
                    })
    return news_list


def save_news(headline, description, author, category, location="Global"):
    date = datetime.now().strftime("%Y-%m-%d")
    with open("news.txt", "a") as f:
        f.write(f"{headline}|{description}|{author}|{category}|{date}|{location}\n")
    log_activity(session.get("username", "Guest"), f"Added news: {headline}")


def read_users():
    users = {}
    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                username, password, role = line.strip().split("|")
                users[username] = {"password": password, "role": role}
    return users

def save_user(username, password, role="Normal"):
    with open("users.txt", "a") as f:
        f.write(f"{username}|{password}|{role}\n")

# ------------------------------
# Routes
# ------------------------------

@app.route("/")
def home():
    return render_template("home.html", app_name="The BroadCast", launch_date="2025-08-21")

@app.route("/news")
def news():
    news_list = read_news()
    return render_template("news.html", news_list=news_list)

@app.route("/add_news", methods=["GET", "POST"])
def add_news():
    if "username" not in session or session.get("role") not in ["Normal", "Admin"]:
        flash("You need to login to add news!")
        return redirect(url_for("login"))
    if request.method == "POST":
        headline = request.form["headline"]
        description = request.form["description"]
        author = request.form["author"]
        category = request.form["category"]
        save_news(headline, description, author, category)
        flash("News added successfully!")
        return redirect(url_for("news"))
    return render_template("add_news.html")

@app.route("/contact")
def contact():
    return render_template("contact.html", admin_email="admin@broadcast.com")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        users = read_users()
        if username in users and users[username]["password"] == password:
            session["username"] = username
            session["role"] = users[username]["role"]
            log_activity(username, "Logged in")
            flash("Login successful!")
            return redirect(url_for("home"))
        else:
            flash("Invalid username or password!")
    return render_template("login.html")

@app.route("/logout")
def logout():
    user = session.get("username", "Guest")
    log_activity(user, "Logged out")
    session.clear()
    flash("Logged out successfully!")
    return redirect(url_for("home"))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        users = read_users()
        if username in users:
            flash("Username already exists!")
        else:
            save_user(username, password)
            flash("Registration successful! Please login.")
            return redirect(url_for("login"))
    return render_template("register.html")

# ------------------------------
# Admin Update / Delete News
# ------------------------------

@app.route("/delete_news/<headline>")
def delete_news(headline):
    if session.get("role") != "Admin":
        flash("Only admin can delete news!")
        return redirect(url_for("news"))
    
    news_list = read_news()
    news_list = [n for n in news_list if n["headline"] != headline]
    
    with open("news.txt", "w") as f:
        for n in news_list:
            f.write(f"{n['headline']}|{n['description']}|{n['author']}|{n['category']}|{n['date']}\n")
    
    log_activity(session.get("username"), f"Deleted news: {headline}")
    flash("News deleted successfully!")
    return redirect(url_for("news"))

# ------------------------------
# Run Server
# ------------------------------

if __name__ == "__main__":
    app.run(debug=True)
