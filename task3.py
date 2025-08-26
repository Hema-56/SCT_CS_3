# task3_official.py
from flask import Flask, render_template_string, request
import re

app = Flask(__name__)

# HTML template
page = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Official Registration</title>
    <style>
        body {
            background-color: #0D1117;
            color: #EAEAEA;
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .container {
            background-color: #161B22;
            padding: 40px;
            border-radius: 15px;
            box-shadow: 0px 0px 20px rgba(0, 173, 181, 0.5);
            width: 400px;
            text-align: center;
        }
        h2 {
            color: #00ADB5;
        }
        input[type=text], input[type=password] {
            width: 90%;
            padding: 12px;
            margin: 10px 0;
            border: none;
            border-radius: 8px;
            outline: none;
        }
        .toggle-btn {
            position: relative;
            left: 140px;
            top: -35px;
            cursor: pointer;
            color: #00ADB5;
            font-size: 14px;
        }
        button {
            background-color: #00ADB5;
            border: none;
            color: white;
            padding: 12px 20px;
            margin-top: 15px;
            border-radius: 8px;
            cursor: pointer;
            width: 100%;
        }
        button:hover {
            background-color: #008C8C;
        }
        .result {
            margin-top: 20px;
            font-size: 18px;
            font-weight: bold;
        }
        .weak { color: #FF4C4C; }
        .moderate { color: #FFD93D; }
        .strong { color: #4CAF50; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🔐 Official Registration</h2>
        <form method="POST">
            <input type="text" name="username" placeholder="Enter Username" required><br>
            <div style="position: relative;">
                <input type="password" id="password" name="password" placeholder="Enter Password" required>
                <span class="toggle-btn" onclick="togglePassword()">👁 Show</span>
            </div>
            <button type="submit">Register</button>
        </form>
        {% if strength %}
            <div class="result {{ strength_class }}">
                Password Strength: {{ strength }}
            </div>
        {% endif %}
    </div>

    <script>
        function togglePassword() {
            let passField = document.getElementById("password");
            let toggleBtn = document.querySelector(".toggle-btn");
            if (passField.type === "password") {
                passField.type = "text";
                toggleBtn.textContent = "🙈 Hide";
            } else {
                passField.type = "password";
                toggleBtn.textContent = "👁 Show";
            }
        }
    </script>
</body>
</html>
"""

# Strength check function
def check_strength(password):
    length = len(password) >= 8
    upper = re.search(r"[A-Z]", password) is not None
    lower = re.search(r"[a-z]", password) is not None
    digit = re.search(r"[0-9]", password) is not None
    special = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is not None

    score = sum([length, upper, lower, digit, special])

    if score <= 2:
        return "Weak", "weak"
    elif score in [3, 4]:
        return "Moderate", "moderate"
    else:
        return "Strong", "strong"

@app.route("/", methods=["GET", "POST"])
def home():
    strength = None
    strength_class = ""
    if request.method == "POST":
        password = request.form["password"]
        strength, strength_class = check_strength(password)
    return render_template_string(page, strength=strength, strength_class=strength_class)

if __name__ == "__main__":
    app.run(debug=True)
