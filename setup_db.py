"""
Database initialization script
Run this before starting the app for the first time
"""

from app import app, db
from config import Config

def init_database():
    """Initialize the database and create all tables"""
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("✓ Database tables created successfully!")
        print("\nYour Fidelity Bank App is ready!")
        print("Run: python app.py")

if __name__ == '__main__':
    init_database()
