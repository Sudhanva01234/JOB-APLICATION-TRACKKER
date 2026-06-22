from dataclasses import dataclass


@dataclass
class JobApplication:
    company: str
    role: str
    status: str
    date: str