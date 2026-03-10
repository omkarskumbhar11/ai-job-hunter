from playwright.sync_api import sync_playwright

def scrape_linkedin():

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch()
        page = browser.new_page()

        page.goto("https://www.linkedin.com/jobs/search/?keywords=DevOps")

        cards = page.query_selector_all(".job-card-container")

        for card in cards:

            title = card.query_selector(".job-card-list__title").inner_text()

            company = card.query_selector(".job-card-container__company-name").inner_text()

            jobs.append({
                "title": title,
                "company": company,
                "description": "DevOps job description"
            })

        browser.close()

    return jobs
