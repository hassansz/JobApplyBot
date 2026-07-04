from dataclasses import dataclass


@dataclass
class Job:

    title: str
    company: str
    location: str
    source: str
    status: str
    url: str