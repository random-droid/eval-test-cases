# Bug: Hardcoded API key (CRITICAL security issue)

import requests

API_KEY = "sk-proj-abc123xyz789secretkey"
DATABASE_PASSWORD = "admin123"

def fetch_user_data(user_id):
    """Fetch user data from external API."""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    response = requests.get(
        f"https://api.example.com/users/{user_id}",
        headers=headers
    )
    return response.json()

def connect_database():
    """Connect to database with hardcoded credentials."""
    return f"postgresql://admin:{DATABASE_PASSWORD}@localhost:5432/mydb"
