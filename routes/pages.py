import os
import time
from fastapi import APIRouter, Request, Depends, Form, BackgroundTasks
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from dependencies import require_login
from db import SessionLocal
from models import PlaylistTrack,Playlist
from cons import MY_LIST
from markov_model.markovian import generate_joke
from services.create_music_visual_session import create_music_visual_session
from dependencies import require_login

router = APIRouter()
templates = Jinja2Templates(directory="static/html")

# Helper function while waiting to video
GENERATED_RESULTS = {}
def generate_and_store(user_id, primes, job_id):
    try:
        result = create_music_visual_session(user_id, primes)

        GENERATED_RESULTS[job_id] = {
            "video": result["video_rel"],
            "audio": result["audio_rel"],
            "track_id": result["track_id"]
        }

        # delete video after 3 mins
        from threading import Thread

        Thread(
            target=delete_file,
            args=(result["video_abs"], 180)
        ).start()

    except Exception as e:
        print("Generation failed:", e)


@router.get("/welovemath")
def welovemath(request: Request, user_id = Depends(require_login)):

    if hasattr(user_id, "status_code"):  # if redirect
        return user_id

    return templates.TemplateResponse(
        "home.html",
        {"request": request}
    )

# Helper Function to Delete Animation
def delete_file(path: str,seconds):
    time.sleep(seconds)
    try:
        if os.path.exists(path):
            os.remove(path)
            print(f"Deleted temp file: {path}")
    except Exception as e:
        print(f"Error deleting file {path}: {e}")


@router.get("/music")
def music(request: Request, user_id=Depends(require_login)):

    if hasattr(user_id, "status_code"):
        return user_id

    return templates.TemplateResponse(
        "music.html",
        {
            "request": request,
            "primes": MY_LIST
        }
    )



@router.post("/music")
def generate_music(
    request: Request,
    selected_primes: list[int] = Form(...),
    user_id=Depends(require_login)
):
    if hasattr(user_id, "status_code"):
        return user_id

    selected_primes = list(set(p for p in selected_primes if p in MY_LIST))

    if len(selected_primes) == 0 or len(selected_primes) > 5:
        return RedirectResponse(url="/music", status_code=303)

    # store primes temporarily
    request.session["pending_primes"] = selected_primes

    return RedirectResponse("/loading", status_code=303)


@router.post("/add-to-playlist")
def add_to_playlist(
    playlist_id: int = Form(...),
    track_id: int = Form(...),
    user_id=Depends(require_login)
):
    if hasattr(user_id, "status_code"):
        return user_id

    with SessionLocal() as db:

        # Check playlist belongs to user (security!)
        playlist = db.query(Playlist).filter_by(
            id=playlist_id,
            user_id=user_id
        ).first()

        if playlist is None:
            return RedirectResponse("/music", status_code=303)

        # Prevent duplicates
        existing = db.query(PlaylistTrack).filter_by(
            playlist_id=playlist_id,
            track_id=track_id
        ).first()

        if existing:
            return RedirectResponse("/music", status_code=303)

        pt = PlaylistTrack(
            playlist_id=playlist_id,
            track_id=track_id
        )

        db.add(pt)
        db.commit()

    return RedirectResponse("/music", status_code=303)


@router.get("/loading")
def loading(
    request: Request,
    background_tasks: BackgroundTasks,
    user_id=Depends(require_login)
):
    if hasattr(user_id, "status_code"):
        return user_id

    selected_primes = request.session.get("pending_primes")

    if not selected_primes:
        return RedirectResponse("/music", status_code=303)

    # create job id
    job_id = f"{user_id}_{time.time()}"
    request.session["job_id"] = job_id

    # start background generation
    background_tasks.add_task(
        generate_and_store,
        user_id,
        selected_primes,
        job_id
    )

    joke = generate_joke()

    return templates.TemplateResponse(
        "loading.html",
        {
            "request": request,
            "joke": joke
        }
    )


@router.get("/result")
def result(request: Request, user_id=Depends(require_login)):

    if hasattr(user_id, "status_code"):
        return user_id

    job_id = request.session.get("job_id")

    if not job_id:
        return RedirectResponse("/music", status_code=303)

    result = GENERATED_RESULTS.get(job_id)

    if not result:
        return RedirectResponse("/loading", status_code=303)

    # cleanup after success
    GENERATED_RESULTS.pop(job_id, None)
    request.session.pop("job_id", None)

    with SessionLocal() as db:
        playlists = db.query(Playlist).filter_by(user_id=user_id).all()

    return templates.TemplateResponse(
        "music_result.html",
        {
            "request": request,
            "video": result["video"],
            "audio": result["audio"],
            "track_id": result["track_id"],
            "playlists": playlists
        }
    )


@router.get("/job-status")
def job_status(request: Request, user_id=Depends(require_login)):
    job_id = request.session.get("job_id")
    if not job_id:
        return {"status": "none"}

    if job_id in GENERATED_RESULTS:
        return {"status": "ready"}

    return {"status": "processing"}


@router.get("/generate-joke")
def generate_joke_api():
    return {"joke": generate_joke()}

# Gauss - info page
@router.get ("/gaussinfo")
def gaussinfo(request: Request, user_id=Depends(require_login)):
    if hasattr(user_id, "status_code"):
        return user_id

    return templates.TemplateResponse(
        "gauss_information.html",
        {"request": request}
    )

# Query Selection Page
@router.get("/queries")
def queries_page(
    request: Request,
    query: int = 1,
    playlist_id: int | None = None,
    user_id = Depends(require_login)
):
    from queries.querymap import query_map

    # Not logged in
    if hasattr(user_id, "status_code"):
        return user_id

    if query not in query_map:
        return RedirectResponse("/errorpage", status_code=303)

    with SessionLocal() as session:

        selected_query = query_map[query]

        # Special handling for query 3
        if query == 3:
            results = selected_query(session, user_id)
        elif query == 5:
            results = query_map[query](session)
        else:
            results = selected_query(session)


    return templates.TemplateResponse(
        "queries.html",
        {
            "request": request,
            "results": results,
            "current_query": query
        }
    )

@router.get('/errorpage')
def errorpage(request: Request, user_id=Depends(require_login)):
    if hasattr(user_id, "status_code"):
        return user_id
    return templates.TemplateResponse(
        "error_page.html",
        {"request": request}
    )