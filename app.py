from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.stock import router as stock_router
from api.auth import router as auth_router

app = FastAPI(title="PurpleStock API", version="1.0.0")

# --- CORS (REQUIRED for frontend) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(stock_router, prefix="/api/stock", tags=["stock"])
app.include_router(auth_router, prefix="/api/auth", tags=["auth"])

# --- ROOT ROUTE ---
@app.get("/")
def root():
    return {"status": "ok", "message": "PurpleStock backend running"}