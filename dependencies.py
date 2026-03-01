from fastapi import Request
from fastapi.responses import RedirectResponse

def require_login(request: Request):
    user_id = request.session.get("user_id")
    print("SESSION:", request.session)

    if not user_id:
        return RedirectResponse("/login", status_code=303)

    return user_id



