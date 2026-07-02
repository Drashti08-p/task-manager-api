from dataclasses import dataclass
from datetime import datetime


@dataclass
class Task:
    id:int
    title:str
    description:str
    status:str
    priority:str
    created_at:datetime