# vercel_api.py - Vercel compatible API handler for FastAPI
import os
import sys
from pathlib import Path

# Add the backend directory to the path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
import traceback
import logging
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Import the main app components
try:
    # Try absolute imports first
    from api.v1.auth import router as auth_router
    from api.v1.tasks import router as tasks_router
    from src.api.chat_router import router as chat_router  # Import chat router for Todo AI Chatbot
    from config import settings
    from integration import register_integration_endpoints
except ImportError:
    # Fallback to relative imports
    from .api.v1.auth import router as auth_router
    from .api.v1.tasks import router as tasks_router
    from .src.api.chat_router import router as chat_router  # Import chat router for Todo AI Chatbot
    from .config import settings
    from .integration import register_integration_endpoints

# Set up rate limiter
limiter = Limiter(key_func=get_remote_address)
logger.info("Rate limiter initialized")

# Create the app
app = FastAPI(title=settings.PROJECT_NAME)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Configure CORS for Vercel deployment
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://*.vercel.app",  # Allow Vercel deployments
        "http://localhost:3000",  # Local development
        "http://localhost:3001",  # Alternative local port
        "http://127.0.0.1:3000",  # Alternative local address
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global exception handlers
@app.exception_handler(StarletteHTTPException)
async def custom_http_exception_handler(request, exc):
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.detail if hasattr(exc, 'detail') else "An error occurred",
            "code": f"HTTP_{exc.status_code}",
            "timestamp": str(exc.headers.get('date', '')),
            "path": str(request.url.path)
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    logger.error(f"Validation Error: {exc}")
    return JSONResponse(
        status_code=422,
        content={
            "error": "Validation error",
            "code": "VALIDATION_ERROR",
            "details": exc.errors(),
            "timestamp": "",
            "path": str(request.url.path)
        }
    )

@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    logger.error(f"General Exception: {str(exc)}\n{traceback.format_exc()}")
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "code": "INTERNAL_ERROR",
            "timestamp": "",
            "path": str(request.url.path)
        }
    )

# Include API routers
app.include_router(auth_router, prefix=settings.API_V1_STR)
app.include_router(tasks_router, prefix=settings.API_V1_STR)
app.include_router(chat_router, prefix=settings.API_V1_STR)  # Include chat router for Todo AI Chatbot

# Register integration endpoints with agents and skills
register_integration_endpoints(app)

@app.get("/")
def read_root():
    return {"message": "Secure Todo API Backend", "version": "1.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "todo-backend"}

# For Vercel deployment
try:
    from asgi_proxy import asgi_proxy
    import asyncio
    
    def handler(event, context):
        return asyncio.run(asgi_proxy(app, event, context))
except ImportError:
    # Fallback if asgi_proxy is not available
    def handler(event, context):
        # This is a simplified fallback for demonstration
        # In practice, you'd want to use a proper ASGI adapter
        pass