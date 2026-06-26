from abc import ABC
from abc import abstractmethod

from models.job import JobData


class BaseScraper(ABC):

    @abstractmethod
    def search(
        self,
        keyword: str,
        location: str
    ) -> list[JobData]:
        pass