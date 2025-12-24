from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from database import engine, SessionLocal, Base
from models import ShortURL
from schemas import URLCreate
from utils import generate_short_id

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Short URL Service")

@app.post("/shorten")
def shorten_url(data: URLCreate):
    db = SessionLocal()
    short_id = generate_short_id()
    db_url = ShortURL(short_id=short_id, full_url=data.url)
    db.add(db_url)
    db.commit()
    return {"short_url": short_id}

@app.get("/{short_id}")
def redirect(short_id: str):
    db = SessionLocal()
    url = db.query(ShortURL).filter_by(short_id=short_id).first()
    if not url:
        raise HTTPException(status_code=404, detail="Not found")
    return RedirectResponse(url.full_url)

@app.get("/stats/{short_id}")
def stats(short_id: str):
    db = SessionLocal()
    url = db.query(ShortURL).filter_by(short_id=short_id).first()
    if not url:
        raise HTTPException(status_code=404, detail="Not found")
    return {"short_id": short_id, "full_url": url.full_url}
