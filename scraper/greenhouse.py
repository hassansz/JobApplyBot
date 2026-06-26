from models.job import JobData
from scrapers.base import BaseScraper


class GreenhouseScraper(BaseScraper):

    def search(
        self,
        keyword,
        location
    ):

        print("Searching Greenhouse...")

        return []