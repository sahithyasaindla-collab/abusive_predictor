from flask import Flask, render_template, request
from detector import detect_language, find_abusive_words
from datetime import datetime
import re

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    severity = ""
    highlighted_text = ""
    score = 0
    suggestions = {}
    meter_color = "green"

    if request.method == "POST":

        text = request.form["text"]

        # Auto language detection
        language = detect_language(text)

        # Get abusive words + suggestions
        abusive_words, suggestions = find_abusive_words(text, language)

        # Highlight abusive words (CASE INSENSITIVE)
        highlighted_text = text

        for word in abusive_words:
            pattern = re.compile(re.escape(word), re.IGNORECASE)

            highlighted_text = pattern.sub(
                lambda match: f"<span class='bad'>{match.group()}</span>",
                highlighted_text
            )

        # Result + Severity
        if abusive_words:

            result = "❌ Abusive Text Detected"
            count = len(abusive_words)

            if count == 1:
                severity = "Low"
            elif count == 2:
                severity = "Medium"
            else:
                severity = "High"

        else:
            result = "✅ Clean Text"
            severity = "None"

        # Abuse Score (%)
        total_words = max(len(text.split()), 1)
        score = (len(abusive_words) / total_words) * 100
        score = round(score, 2)

        # ✅ FIXED: Meter color based on severity
        if severity == "None":
            meter_color = "green"
        elif severity in ["Low", "Medium"]:
            meter_color = "yellow"
        else:
            meter_color = "red"

        # History logging
        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(
                f"{datetime.now()} | {language} | {text} | {result} | Severity: {severity} | Score: {score}%\n"
            )

    return render_template(
        "index.html",
        result=result,
        severity=severity,
        text=highlighted_text,
        score=score,
        suggestions=suggestions,
        meter_color=meter_color
    )


# -----------------------------
# Admin History Page
# -----------------------------
@app.route("/history")
def history():

    try:
        with open("history.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()
    except:
        lines = []

    return render_template("history.html", history=lines)


if __name__ == "__main__":
    app.run(debug=True)