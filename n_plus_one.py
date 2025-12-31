# Bug: N+1 query problem (performance issue)

class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Order:
    def __init__(self, id, user_id, total):
        self.id = id
        self.user_id = user_id
        self.total = total

def get_all_users():
    """Simulate fetching all users."""
    return [User(i, f"User {i}") for i in range(100)]

def get_orders_for_user(user_id):
    """Simulate fetching orders for a single user (DB call)."""
    # This would be a database query in real code
    return [Order(i, user_id, 99.99) for i in range(3)]

def generate_user_report():
    """Generate report - N+1 QUERY PROBLEM."""
    users = get_all_users()  # 1 query

    report = []
    for user in users:
        # N queries - one per user!
        orders = get_orders_for_user(user.id)
        total_spent = sum(order.total for order in orders)
        report.append({
            "user": user.name,
            "order_count": len(orders),
            "total_spent": total_spent
        })

    return report
