from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from crud.user_crud import get_user_by_username, create_user

router = APIRouter()
templates = Jinja2Templates(directory="static/html")


@router.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.post("/login")
def login(request: Request,
          username: str = Form(...)):

    user = get_user_by_username(username)

    if user:
        request.session["user_id"] = user.id
        return RedirectResponse(url="/welovemath", status_code=303)

    return templates.TemplateResponse(
        "login.html",
        {"request": request, "error": "User does not exist"}
    )

@router.post("/register")
def register(
    request: Request,
    username: str = Form(...),
    email: str = Form(...)
):

    existing_user = get_user_by_username(username)

    if existing_user:
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Username already exists"}
        )

    new_user = create_user(username=username, email=email)

    if not new_user:
        return templates.TemplateResponse(
            "register.html",
            {"request": request, "error": "Username or email already exists"}
        )

    request.session["user_id"] = new_user.id
    return RedirectResponse("/welovemath", status_code=303)
