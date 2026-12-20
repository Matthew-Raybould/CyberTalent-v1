from flask import Flask, render_template, url_for, request

app = Flask(__name__)


jobs_list = [
    {
        "title": "SOC Analyst",
        "company": "Paper Printer",
        "location": "Pittsburgh",
        "level": "Entry Level"
    },

    {
        "title": "Cyber Security Engineer",
        "company": "Microsoft",
        "location": "Boston",
        "level": "Intermediate"
    },

    {
        "title": "IT Administrator",
        "company": "Big IT Co.",
        "location": "Cincinnati",
        "level": "Expert"
    },

    {
        "title": "Jr. Software Developer",
        "company": "Software Company",
        "location": "San Fransisco",
        "level": "Entry Level"
    },
    
    {
        "title": "IT Help Desk",
        "company": "Houston Tech Solutions",
        "location": "Houston",
        "level": "Intern"
    }
]

@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/jobs")
def jobs():
    query = request.args.get("q", "")
    filtered_jobs = []
    for job in jobs_list:
        if query.lower() in job["title"].lower():
            filtered_jobs.append(job)
    return render_template("jobs.html", filtered_jobs=filtered_jobs)

if __name__ == '__main__':
    app.run(debug=True)