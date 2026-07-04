from database.database import SessionLocal
from database.models import Job


class JobCRUD:

    @staticmethod
    def add(
        title,
        company,
        location,
        source,
        status,
        url
    ):

        session = SessionLocal()

        job = Job(
            title=title,
            company=company,
            location=location,
            source=source,
            status=status,
            url=url
        )

        session.add(job)

        session.commit()

        session.close()

    @staticmethod
    def all():

        session = SessionLocal()

        jobs = session.query(Job).all()

        session.close()

        return jobs