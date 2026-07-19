from fastapi import FastAPI, Request, HTTPException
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
    rem
    try:
        rem = db.get(models.Reminder, Id)
        db.commit()
    finally:
        db.close()
    return rem
@app.patch("/edit")
def edit_reminder(Id,reminder: ReminderCreate):
    db = SessionLocal()
    try:
        rem = db.get(models.Reminder, Id)
        rem.title = reminder.title
        rem.due_date = reminder.due_date
        rem.description = reminder.description
        db.commit()
    finally:
        db.close()
@app.delete("/reminderD")
def delete_reminder(Id: int):
    db = SessionLocal()
    try:
        rem = db.get(models.Reminder, Id)

        if rem is None:
            raise HTTPException(status_code=404, detail="Reminder not found")

        db.delete(rem)
        db.commit()
        return {"message": "Reminder deleted successfully"}
    finally:
        db.close()