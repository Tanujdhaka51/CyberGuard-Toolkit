from flask import Flask, render_template, request
import random
import string
import hashlib

app = Flask(__name__)

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Medium"
    else:
        return "Strong"

def generate_password(length=12):
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(random.choice(characters) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def home():
    password_strength = ""
    url_result = ""
    generated_password = ""
    md5_hash = ""
    sha256_hash = ""

    if request.method == "POST":

        if "password" in request.form:
            password_strength = check_password_strength(
                request.form["password"]
            )

        if "generate" in request.form:
            generated_password = generate_password()

        if "text" in request.form:
            text = request.form["text"]
            md5_hash = hashlib.md5(text.encode()).hexdigest()
            sha256_hash = hashlib.sha256(text.encode()).hexdigest()
        if "url" in request.form:
            url = request.form["url"].lower()

            suspicious = [
                "login",
                "verify",
                "bank",
                "secure",
                "update",
                "@",
                ".xyz",
                ".top",
                ".click"
            ]

            if any(word in url for word in suspicious):
                url_result = "⚠️ Suspicious URL"
            else:
                url_result = "✅ Looks Safe"
    return render_template(
        "index.html",
        password_strength=password_strength,
        generated_password=generated_password,
        md5_hash=md5_hash,
        sha256_hash=sha256_hash,
        url_result=url_result,
    )

if __name__ == "__main__":
    app.run(debug=True)
