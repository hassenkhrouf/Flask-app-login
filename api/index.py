import os
import sys

# Make the project root importable so `app.py` can be loaded from the function.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app  # noqa: E402,F401

# Vercel's Python runtime looks for a module-level WSGI app named `app`.
