from database.crud import JobCRUD


class JobService:

    @staticmethod
    def save(job):

        return JobCRUD.add_job(job)

    @staticmethod
    def all():

        return JobCRUD.get_jobs()