from flask import Flask, render_template
from process_emails import analyze_emails

app = Flask(__name__)

@app.route("/")
def dashboard():
    emails = analyze_emails()
    return render_template("dashboard.html", emails=emails)

if __name__ == "__main__":
    app.run(debug=True)
