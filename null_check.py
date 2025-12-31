# Bug: Missing null/None checks

def process_user_profile(user):
    """Process user profile - MISSING null checks."""
    # Bug: No check if user is None
    name = user.name.upper()

    # Bug: No check if address exists
    city = user.address.city

    # Bug: No check if preferences exists or has 'theme' key
    theme = user.preferences["theme"]

    return {
        "display_name": name,
        "location": city,
        "theme": theme
    }

def calculate_discount(order):
    """Calculate discount - MISSING null checks."""
    # Bug: No check if coupon exists
    discount_percent = order.coupon.discount_percent

    # Bug: No check if items exist or list is empty
    first_item_price = order.items[0].price

    return first_item_price * (discount_percent / 100)

def get_nested_value(data):
    """Get deeply nested value - WILL crash on missing keys."""
    # Bug: No safe navigation for nested structure
    return data["response"]["data"]["users"][0]["email"]
