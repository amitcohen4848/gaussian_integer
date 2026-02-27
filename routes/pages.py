from fastapi import APIRouter, Request, Depends
from fastapi.templating import Jinja2Templates
from dependencies import require_login

router = APIRouter()
templates = Jinja2Templates(directory="static/html")

@router.get("/welovemath")
def welovemath(request: Request, user_id = Depends(require_login)):

    if hasattr(user_id, "status_code"):  # if redirect
        return user_id

    return templates.TemplateResponse(
        "home.html",
        {"request": request}
    )


