from flask import Flask, render_template, url_for, request
from api import fetch_jobs
import json

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/jobs")
def jobs():
    query = request.args.get("q", "")
    filtered_jobs = []

    job_data = fetch_jobs()

    for job in job_data:
        if query.lower() in job["title"].lower():
            filtered_jobs.append(job)
    return render_template("jobs.html", filtered_jobs=filtered_jobs)


if __name__ == '__main__':
    app.run(debug=True)