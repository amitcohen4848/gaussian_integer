from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from routes import users, auth, pages
from db import engine
from sqlalchemy import text
import logging

# logger to see if DB init succesfully
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    SessionMiddleware,
    secret_key="super-secret-key"
)

# include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(pages.router)

@app.on_event("startup")
def check_database_connection():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("Database connected successfully.")
    except Exception as e:
        logger.error("Database connection failed.")
        raise e

# root redirect while going into link
@app.get("/")
def root():
    return RedirectResponse(url="/login")


