import requests

from models.job import Job


class GreenhouseScraper:

    def search(self, company: str):

        jobs = []

        url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

        try:

            response = requests.get(url, timeout=15)

            if response.status_code != 200:
                return jobs

            data = response.json()

            for item in data.get("jobs", []):

                location = ""

                if item.get("location"):
                    location = item["location"].get("name", "")

                jobs.append(

                    Job(
                        title=item.get("title", ""),
                        company=company.capitalize(),
                        location=location,
                        source="Greenhouse",
                        status="New",
                        url=item.get("absolute_url", "")
                    )

                )

        except Exception as e:

            print(e)

        return jobs