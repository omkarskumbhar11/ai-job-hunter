from scrapers.linkedin_scraper import scrape_linkedin
from ai.job_matcher import score_job

def run():

    jobs = scrape_linkedin()

    for job in jobs:

        score = score_job(job["description"])

        if score > 50:
            print("Good Match:", job["title"], job["company"])

if __name__ == "__main__":
    run()
