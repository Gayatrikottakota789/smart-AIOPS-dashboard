from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from backend.routers import log_analyser, reconciliation

# Load .env file (reads GROQ_API_KEY)
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="SmartOps AI Dashboard",
    description="AI Log Analyser + E-Commerce Reconciliation API",
    version="1.0.0"
)

# Allow Streamlit (frontend) to talk to FastAPI (backend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers (connect the API routes)
app.include_router(log_analyser.router, prefix="/api", tags=["Log Analyser"])
app.include_router(reconciliation.router, prefix="/api", tags=["Reconciliation"])


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "ok", "message": "SmartOps AI Dashboard is running!"}
