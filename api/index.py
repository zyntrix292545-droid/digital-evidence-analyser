import sys
import os

# Add parent directory to path so app.py and analyzer module can be imported properly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
