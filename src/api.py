from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.engine import generate_debate
import traceback

app = FastAPI(title="Debate Engine")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class DebateRequest(BaseModel):
    topic: str
    depth: str = "standard"


@app.post("/debate")
async def debate(req: DebateRequest):
    if not req.topic.strip():
        raise HTTPException(400, "Topic required")
    try:
        return generate_debate(req.topic, req.depth)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(500, str(e))


@app.get("/health")
def health():
    return {"status": "ok"}


app.mount("/", StaticFiles(directory="frontend", html=True), name="static")
