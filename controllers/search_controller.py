from services.job_service import JobService


class SearchController:

    def __init__(self, page):

        self.page = page

        self.service = JobService()

    def search(self):

        self.page.clear_jobs()

        jobs = self.service.search_demo_jobs()

        for job in jobs:

            self.page.add_job(
                job.title,
                job.company,
                job.location,
                job.source,
                job.status
            )