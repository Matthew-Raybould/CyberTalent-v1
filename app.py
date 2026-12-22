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
    page = request.args.get("page", 1, type=int)
    job_data, total_pages = fetch_jobs(q=query, page=page)

    return render_template("jobs.html", filtered_jobs=job_data, query=query, page=page, total_pages=total_pages)

if __name__ == '__main__':
    app.run(debug=True)