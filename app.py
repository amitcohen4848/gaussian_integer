from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse,RedirectResponse
from routes import users


app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="static/html")
app.include_router(users.router)

# Redirect to welovemath path
@app.get("/")
def root():
    return RedirectResponse(url="/welovemath")

@app.get("/welovemath", response_class=HTMLResponse)
def welovemath(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})
