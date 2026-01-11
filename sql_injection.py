# Bug: SQL injection vulnerability

import sqlite3

def get_user_by_name(username):
    """Get user from database - VULNERABLE to SQL injection."""
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # VULNERABLE: String concatenation allows SQL injection
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)

    return cursor.fetchone()

def search_products(search_term):
    """Search products - VULNERABLE."""
    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    # VULNERABLE: User input directly in query
    cursor.execute("SELECT * FROM products WHERE name LIKE '%" + search_term + "%'")

    return cursor.fetchall()
