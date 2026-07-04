from scraper.greenhouse import GreenhouseScraper


class JobService:

    def __init__(self):

        self.greenhouse = GreenhouseScraper()

    def search_demo_jobs(self):

        companies = [

            "openai",
            "stripe",
            "notion"
        ]

        jobs = []

        for company in companies:

            jobs.extend(

                self.greenhouse.search(company)

            )

        return jobs