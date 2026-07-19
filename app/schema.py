from pydantic import BaseModel
from datetime import date
class ReminderCreate(BaseModel):
    title: str
    description: str
    due_date: date

