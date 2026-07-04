import requests

from models.job import Job


class GreenhouseScraper:

    BASE_URL = "https://boards-api.greenhouse.io/v1/boards"

    def search(self, company):

        jobs = []

        url = f"{self.BASE_URL}/{company}/jobs"

        try:

            response = requests.get(url, timeout=10)

            if response.status_code != 200:
                return jobs

            data = response.json()

            for item in data.get("jobs", []):

                jobs.append(

                    Job(
                        title=item.get("title", ""),
                        company=company.title(),
                        location=item.get("location", {}).get("name", ""),
                        source="Greenhouse",
                        status="New",
                        url=item.get("absolute_url", "")
                    )

                )

        except Exception as e:

            print("Greenhouse:", e)

        return jobs