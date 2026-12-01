# create a @tool function get_order_status that searches by order ID, tracking ID, or email
from langchain_core.tools import tool
from snackstack.data.orders import orders

@tool
def get_order_status(order_id: int = None, tracking_id: str = None, email: str = None) -> str:
    # Implement the logic to search orders by order ID, tracking ID, or email
    if order_id is not None:
        for order in orders.values():
            if order["order_id"] == order_id:
                return str(order)
    if tracking_id is not None:
        for order in orders.values():
            if order["tracking_id"] == tracking_id:
                return str(order)
    if email is not None:
        for order in orders.values():
            if order["customer_email"] == email:
                return str(order)
    return "Order not found"

