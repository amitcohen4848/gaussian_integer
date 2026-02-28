from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from crud.user_crud import get_user_by_username, create_user
from models import UserPersonalInfo, User
from db import SessionLocal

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
    email: str = Form(...),
    first_name: str = Form(...),
    last_name: str = Form(...),
    country: str = Form(...),
    sex: str = Form(...)
):

    with SessionLocal() as db:

        existing_user = db.query(User).filter_by(username=username).first()
        if existing_user:
            return templates.TemplateResponse(
                "register.html",
                {"request": request, "error": "Username already exists"}
            )

        # 1️⃣ Create User
        new_user = User(
            username=username,
            email=email
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        # 2️⃣ Create Personal Info (1:1)
        personal = UserPersonalInfo(
            user_id=new_user.id,
            first_name=first_name,
            last_name=last_name,
            country=country,
            sex=sex
        )

        db.add(personal)
        db.commit()

        request.session["user_id"] = new_user.id

        return RedirectResponse("/welovemath", status_code=303)
