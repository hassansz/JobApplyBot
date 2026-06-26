from sqlalchemy.exc import IntegrityError

from database.database import SessionLocal
from database.models import Job


class JobCRUD:

    @staticmethod
    def add_job(
        title,
        company,
        location,
        salary,
        description,
        url,
        source
    ):

        session = SessionLocal()

        try:

            job = Job(
                title=title,
                company=company,
                location=location,
                salary=salary,
                description=description,
                url=url,
                source=source
            )

            session.add(job)

            session.commit()

            return True

        except IntegrityError:

            session.rollback()

            return False

        finally:

            session.close()

    @staticmethod
    def get_jobs():

        session = SessionLocal()

        jobs = session.query(Job).all()

        session.close()

        return jobs

    @staticmethod
    def delete_job(job_id):

        session = SessionLocal()

        job = session.query(Job).filter(Job.id == job_id).first()

        if job:

            session.delete(job)

            session.commit()

        session.close()

    @staticmethod
    def update_status(job_id, status):

        session = SessionLocal()

        job = session.query(Job).filter(Job.id == job_id).first()

        if job:

            job.status = status

            session.commit()

        session.close()