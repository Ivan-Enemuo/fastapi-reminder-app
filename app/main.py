from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import models
from database import engine, SessionLocal
from schema import ReminderCreate


models.Base.metadata.create_all(bind=engine)

app = FastAPI()


app.mount("/static", StaticFiles(directory="C:/Users/HP/Documents/todo 1/app/static"), name="static")

templates = Jinja2Templates(directory="C:/Users/HP/Documents/todo 1/app/templates")

@app.get("/", response_class=HTMLResponse)

def home(request: Request):

    return templates.TemplateResponse(

        request=request,

        name="index.html"

    )
@app.get("/reminders")

def get_reminders():

    db = SessionLocal()

    reminders = db.query(models.Reminder).all()

    db.close()

    return reminders
@app.post("/reminders")
def put_reminders(reminder: ReminderCreate):
    db = SessionLocal()
    try:
        new_reminder = models.Reminder(
            title = reminder.title,
            description = reminder.description,
            due_date = (reminder.due_date)
        )
            
        


        db.add(new_reminder)
        db.commit()
        db.refresh(new_reminder)
    finally:
        db.close()

@app.get("/reminder")
def get_reminder(Id):
    db = SessionLocal()
    rem = db.get(models.Reminder, Id)
    db.commit()
    db.close()
    return rem
@app.patch("/edit")

@app.delete("/reminderD")
def delete_reminder(Id):
    db = SessionLocal()
    rem = db.get(models.Reminder, Id)
    db.delete(rem)
    db.commit()
    db.close()