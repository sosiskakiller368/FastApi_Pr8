from fastapi import FastAPI
from database.connection import create_db_and_tables
from routes.events import event_router
from routes.users import user_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(event_router)
app.include_router(user_router)
