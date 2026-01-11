# Good code - should have minimal or no issues

import os
from typing import Optional, List
from dataclasses import dataclass

@dataclass
class User:
    id: int
    name: str
    email: str

def get_api_key() -> str:
    """Get API key from environment variable."""
    api_key = os.environ.get("API_KEY")
    if not api_key:
        raise ValueError("API_KEY environment variable not set")
    return api_key

def get_user_by_id(user_id: int, users: List[User]) -> Optional[User]:
    """Safely get user by ID with proper typing."""
    for user in users:
        if user.id == user_id:
            return user
    return None

def calculate_total(prices: List[float]) -> float:
    """Calculate total with input validation."""
    if not prices:
        return 0.0

    if any(p < 0 for p in prices):
        raise ValueError("Prices cannot be negative")

    return sum(prices)

def safe_divide(a: float, b: float) -> Optional[float]:
    """Safely divide two numbers."""
    if b == 0:
        return None
    return a / b
