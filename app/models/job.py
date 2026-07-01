from dataclasses import dataclass
from typing import List


@dataclass
class Job:

    job_id: str

    title: str

    company: str

    experience: str

    location: str

    description: str

    skills: List[str]

    posted_date: str

    job_url: str