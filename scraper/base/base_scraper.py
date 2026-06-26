from abc import ABC
from abc import abstractmethod


class BaseScraper(ABC):

    @abstractmethod
    def login(self):
        pass

    @abstractmethod
    def search_jobs(self):
        pass

    @abstractmethod
    def save_jobs(self):
        pass