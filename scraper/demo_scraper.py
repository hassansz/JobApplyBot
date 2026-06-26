from scraper.scraper import Scraper
from models.job import JobData


class DemoScraper(Scraper):

    def search(self):

        self.page.goto("https://example.com")

        job = JobData(
            title="Python Developer",
            company="Example Inc.",
            location="Remote",
            salary="Unknown",
            description="Demo job",
            url="https://example.com/job1",
            source="Demo"
        )

        return [job]