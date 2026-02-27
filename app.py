from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from routes import users, auth, pages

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

# root redirect while going into link
@app.get("/")
def root():
    return RedirectResponse(url="/login")