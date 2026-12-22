import json
import math
import requests

url = "https://himalayas.app/jobs/api"

#job title = title
#Company name = companyName
#location = locationRestrictions
#job application link = applicationLink

def fetch_jobs(limit=20, q="", page=1):

    if q == "":
        url = "https://himalayas.app/jobs/api"
        params = {"limit": limit}
    else:
        url = "https://himalayas.app/jobs/api/search"
        params = {"q": q,
                  "page": page}

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()
    data = response.json()

    jobs = data["jobs"]
    total_jobs = data.get("totalCount")
    api_limit = data.get("limit")

    total_pages = math.ceil(total_jobs / api_limit)


    cleaned_jobs = []

    for job in jobs:
        clean_job = {
            "title": job["title"],
            "company": job["companyName"],
            "location": job["locationRestrictions"],
            "applicationLink": job["applicationLink"]
        }

        cleaned_jobs.append(clean_job)

    return cleaned_jobs, total_pages