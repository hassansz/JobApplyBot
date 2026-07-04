from manager.search_manager import SearchManager


class JobService:

    def __init__(self):

        self.manager = SearchManager()

    def search_jobs(self, keyword, location):

        return self.manager.search(
            keyword,
            location
        )