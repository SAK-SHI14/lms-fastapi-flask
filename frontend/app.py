from flask import Flask, render_template, request, redirect, url_for, flash
import requests

app = Flask(__name__)
app.secret_key = "secret-key"

FASTAPI_URL = "http://127.0.0.1:8000/users/"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")

        payload = {
            "name": name,
            "email": email
        }

        response = requests.post(FASTAPI_URL, json=payload)

        if response.status_code == 200:
            flash("User added successfully!", "success")
        else:
            flash("Error adding user", "error")

        return redirect(url_for("index"))

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)