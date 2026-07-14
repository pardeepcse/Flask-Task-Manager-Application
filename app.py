from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "taskmanager123"

# Store users and tasks (No Database)
users = {"pardeeplimba_1322" : "123",
         "nimrat_456" : "456",
         "ketan_789" : "789",
         "himanshu_012" : "012"}

tasks = { "pardeeplimba_1322" : [
            "learn flask",
            "complete assignment"
],
"nimrat_456" : [
    "learn python",
    "complete work"
],
"ketan_789" : [
    "learn html",
    "complete copy work"
],
"himanshu_012" : [
    "learn css",
    "complete home work"
]

}


# -------------------- Home --------------------

@app.route("/")
def index():
    if "username" in session:
        return redirect("/home")
    return redirect("/login")


# -------------------- Register --------------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users:
            return render_template(
              "register.html",
             error="User already exists!"
            ) 

        users[username] = password
        tasks[username] = []

        return redirect("/login")

    return render_template("register.html")


# -------------------- Login --------------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            session["username"] = username
            return redirect("/home")

        return "Invalid Username or Password"

    return render_template("login.html")


# -------------------- Home Page --------------------

@app.route("/home", methods=["GET", "POST"])
def home():

    if "username" not in session:
        return redirect("/login")

    username = session["username"]

    if request.method == "POST":

        task = request.form["task"]

        if task:
            tasks[username].append(task)

    return render_template(
        "home.html",
        tasks=tasks[username]
    )


# -------------------- Delete Task --------------------

@app.route("/delete_task/<int:index>")
def delete_task(index):

    if "username" not in session:
        return redirect("/login")

    username = session["username"]

    if index < len(tasks[username]):
        tasks[username].pop(index)

    return redirect("/home")


# -------------------- Update Password --------------------

@app.route("/update_password", methods=["GET", "POST"])
def update_password():

    if "username" not in session:
        return redirect("/login")

    username = session["username"]

    if request.method == "POST":

        new_password = request.form["new_password"]

        users[username] = new_password

        return redirect("/home")

    return render_template("update_password.html")


# -------------------- Delete Account --------------------

@app.route("/delete_account", methods=["GET", "POST"])
def delete_account():

    if "username" not in session:
        return redirect("/login")

    username = session["username"]

    if request.method == "POST":

        users.pop(username)
        tasks.pop(username)

        session.pop("username")

        return redirect("/register")

    return render_template("delete_account.html")


# -------------------- Logout --------------------

@app.route("/logout")
def logout():

    session.pop("username", None)

    return redirect("/login")


# -------------------- Run App --------------------

if __name__ == "__main__":
    app.run(debug=True)