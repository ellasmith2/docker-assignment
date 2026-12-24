from flask import Flask, request, render_template_string
import os
import json

app = Flask(__name__)

DATA_DIR = "/app/data"
DATA_FILE = os.path.join(DATA_DIR, "history.json")

os.makedirs(DATA_DIR, exist_ok=True)

def load_history():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return []

def save_history(history):
    with open(DATA_FILE, "w") as file:
        json.dump(history, file, indent=4)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Love Calculator</title>
</head>
<body style="text-align:center; font-family:Arial;
background:#ffe6f0; padding:40px;">

<h1>❤️ Love Calculator ❤️</h1>

<form method="POST">
    <input name="name1" placeholder="Your name" required>
    <input name="name2" placeholder="Partner's name" required>
    <button type="submit">Calculate Love</button>
</form>

{% if result is not none %}
<h2>{{ result }}% Compatibility</h2>
{% endif %}

<h3>Calculation History</h3>

{% for item in history %}
<p>{{ item.name1 }} + {{ item.name2 }} = {{ item.result }}%</p>
{% endfor %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    history = load_history()

    if request.method == "POST":
        name1 = request.form["name1"]
        name2 = request.form["name2"]

        result = sum(ord(c) for c in
                     (name1 + name2).lower()) % 101

        history.append({
            "name1": name1,
            "name2": name2,
            "result": result
        })

        save_history(history)

    return render_template_string(
        HTML, result=result, history=history
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
