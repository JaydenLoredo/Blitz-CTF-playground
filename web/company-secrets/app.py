from flask import Flask, request, redirect, render_template_string, render_template, session
import os

app = Flask(__name__)

app.secret_key = os.environ["SECRET_KEY"]


FLAG1 = "flag{archive_record_this_isnt_the_actual_flag}"
FLAG2 = "flag{backup_record_this_isnt_real_either}"
FLAG = os.environ["REAL_CTF_FLAG"]
app.config["REAL_CTF_FLAG"] = FLAG


@app.route("/")
def login_page():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    session.clear()

    if username == "ren" and password == "mosaic-glacier-glacier-cedar-70":
        session["role"] = "employees"
        return redirect("/employees")

    elif (username == os.environ["CEO_USERNAME"] and
          password == os.environ["CEO_PASSWORD"]):
        session["role"] = "ceo"
        return redirect("/ceo")

    return render_template(
        "login.html",
        error="Invalid username or password. Please try again."
    )


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect("/")


@app.route("/employees")
def employees_page():

    if session.get("role") != "employees":
        return redirect("/")

    return render_template("employees.html")


@app.route("/ceo")
def ceo_page():

    if session.get("role") != "ceo":
        return redirect("/")

    # TODO: Review dashboard's personalization implementation
    username = request.args.get("username", "ceo")

    with open("templates/ceo.html", encoding="utf-8") as file:
        template = file.read()

    template = template.replace("{{ username }}", username)

    return render_template_string(template)


@app.route("/confidential")
def confidential_page():
    if session.get("role") != "ceo":
        return redirect("/")

    return render_template(
        "confidential.html",
        flag1=FLAG1,
        flag2=FLAG2
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
