class ScraperManager:

    def __init__(self):

        self.scrapers = []

    def register(self, scraper):

        self.scrapers.append(scraper)

    def search(
        self,
        keyword,
        location
    ):

        jobs = []

        for scraper in self.scrapers:

            try:

                jobs.extend(
                    scraper.search(
                        keyword,
                        location
                    )
                )

            except Exception as e:

                print(e)

        return jobs
