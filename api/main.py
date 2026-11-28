from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.database import init_db
from core.llm_router import get_active_llm_info
from api.routes.auth import router as auth_router
from api.routes.hunt import router as hunt_router, resume_processor
from api.routes.resume import router as resume_router
from api.routes.community import router as community_router
from api.routes.settings import router as settings_router
from api.routes.analytics import router as analytics_router
from contextlib import asynccontextmanager

from core.embedder import get_embedder
import asyncio

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    if not os.getenv("RESEND_API_KEY"):
        print("WARNING: RESEND_API_KEY not set — email sending will fail.")
    # Warm up SentenceTransformer model asynchronously in background thread
    asyncio.get_running_loop().run_in_executor(None, get_embedder)
    yield

app = FastAPI(lifespan=lifespan)

from fastapi.middleware.gzip import GZipMiddleware
app.add_middleware(GZipMiddleware, minimum_size=500)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://apply-agent-six.vercel.app",
        "https://apply-agent.onrender.com",
        "http://localhost:5173",
        "http://localhost:3000",
        "http://localhost:8000",
    ],
    allow_origin_regex=r"https?://.*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

from fastapi import Request
from fastapi.responses import JSONResponse
import time

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    print(f"ERROR: Unhandled exception processing request {request.method} {request.url.path}: {exc}")
    origin = request.headers.get("origin") or "*"
    return JSONResponse(
        status_code=500,
        headers={
            "Access-Control-Allow-Origin": origin,
            "Access-Control-Allow-Credentials": "true",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "*",
        },
        content={
            "success": False,
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": str(exc),
                "details": str(exc)
            }
        }
    )

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    print(f"INFO:     {request.client.host if request.client else 'client'} - \"{request.method} {request.url.path}\" {response.status_code} ({process_time:.2f}ms)", flush=True)
    return response

# Include routers
app.include_router(auth_router)
app.include_router(hunt_router)
app.include_router(resume_router)
app.include_router(community_router)
app.include_router(settings_router)
app.include_router(analytics_router)

@app.get("/")
async def root():
    return {"status": "online", "message": "Agent Apply Backend API is running successfully."}

@app.get("/api/cron")
async def cron_ping():
    return {"status": "alive", "message": "Keep-alive ping successful"}

@app.get("/api/status")
async def get_status():
    # Keep global status check for resume readiness
    is_ready = resume_processor.is_ready()
    return {
        "resume_ready": is_ready,
        "sections_found": [],
        "summary_preview": ""
    }

from core.auth import get_current_user_optional
from core.database import get_db
from bson import ObjectId
from fastapi import Depends

@app.get("/api/llm/status")
async def get_llm_status(current_user_id: str = Depends(get_current_user_optional)):
    settings = {}
    if current_user_id:
        try:
            db = get_db()
            user = await db.users.find_one(
                {"_id": ObjectId(current_user_id)},
                {
                    "preferred_llm": 1,
                    "ollama_url": 1,
                    "gemini_api_key": 1,
                    "groq_api_key": 1,
                    "openrouter_api_key": 1,
                }
            )
            if user:
                settings = user
        except Exception as e:
            print(f"Warning: /api/llm/status failed to fetch user settings from DB: {e}")
    return get_active_llm_info(settings)

from pydantic import BaseModel

@app.get("/api/user/profile")
def get_user_profile():
    return {"email": os.getenv("GMAIL_ADDRESS", "")}

class FeedbackRequest(BaseModel):
    name: str = ""
    email: str = ""
    message: str

@app.post("/api/feedback")
async def receive_feedback(request: FeedbackRequest):
    print(f"Feedback received from {request.name} ({request.email}): {request.message}")
    return {"success": True, "message": "Feedback received"}

