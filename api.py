import json
import requests

url = "https://himalayas.app/jobs/api"

#job title = title
#Company name = companyName
#location = locationRestrictions
#job application link = applicationLink

def fetch_jobs(limit=5):

    params = {
    "limit": limit
    }

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()

    jobs = data["jobs"]

    cleaned_jobs = []

    for job in jobs:
        clean_job = {
            "title": job["title"],
            "company": job["companyName"],
            "location": job["locationRestrictions"],
            "applicationLink": job["applicationLink"]
        }

        cleaned_jobs.append(clean_job)

    return cleaned_jobs