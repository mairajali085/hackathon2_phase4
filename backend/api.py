# api.py - Vercel compatible entry point for the backend
import os
import sys
from pathlib import Path

# Add the backend directory to the path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

# Import the main app from main.py
from main import app

# Export the app for Vercel
lambda_handler = app