from models.job import Job


def test_job_creation():

    job = Job(
        title="Python Developer",
        company="Test Company",
        location="Remote",
        source="Test",
        status="New",
        url="https://example.com"
    )

    assert job.title == "Python Developer"
    assert job.company == "Test Company"
    assert job.location == "Remote"
    assert job.source == "Test"
    assert job.status == "New"
    assert job.url == "https://example.com"