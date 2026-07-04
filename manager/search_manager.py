from scraper.greenhouse import GreenhouseScraper


class SearchManager:

    def __init__(self):

        self.greenhouse = GreenhouseScraper()

    def search(self, keyword="", location=""):

        jobs = []

        companies = [
            "openai",
            "stripe",
            "notion"
        ]

        for company in companies:

            try:
                results = self.greenhouse.search(company)

                for job in results:

                    if keyword:

                        if keyword.lower() not in job.title.lower():
                            continue

                    jobs.append(job)

            except Exception as e:

                print(f"{company}: {e}")

        return jobs
