from flask import Flask, render_template, request

app = Flask(__name__)

def check_password_strength(password):
    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(char.isupper() for char in password):
        strength += 1
    if any(char.isdigit() for char in password):
        strength += 1
    if any(char in "!@#$%^&*()" for char in password):
        strength += 1

    if strength == 4:
        return "Strong"
    elif strength >= 2:
        return "Medium"
    else:
        return "Weak"

@app.route("/", methods=["GET", "POST"])
def index():
    result = ""
    if request.method == "POST":
        password = request.form["password"]
        result = check_password_strength(password)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
