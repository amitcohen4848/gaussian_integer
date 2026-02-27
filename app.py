from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from starlette.middleware.sessions import SessionMiddleware
from routes import users, auth

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    SessionMiddleware,
    secret_key="super-secret-key"
)

# include routers
app.include_router(auth.router)
app.include_router(users.router)

# root redirect
@app.get("/")
def root():
    return RedirectResponse(url="/login")