# create a @tool function get_order_status that searches by order ID, tracking ID, or email
from langchain_core.tools import tool
from snackstack.data.orders import orders

@tool
def get_order_status(
    order_id: str | None = None,
    tracking_id: str | None = None,
    email: str | None = None,
) -> str:
    """Look up order status and details by order ID (e.g. 'ORD-201'), tracking ID, or customer email."""
    if order_id is not None:
        normalized_id = order_id.strip().upper()
        if normalized_id in orders:
            return str(orders[normalized_id])
    if tracking_id is not None:
        normalized_tracking = tracking_id.strip().upper()
        for order in orders.values():
            if order["tracking_id"].upper() == normalized_tracking:
                return str(order)
    if email is not None:
        normalized_email = email.strip().lower()
        for order in orders.values():
            if order["customer_email"].lower() == normalized_email:
                return str(order)
    return "Order not found"

