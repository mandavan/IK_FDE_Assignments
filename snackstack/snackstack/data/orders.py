# create orders dictionary using order_id as the key, and order details with order_id, item_id, item_name, customer_name, customer_email, status, price, order_date, estimated_delivery, and tracking_id as the value using the order data provided in the comment block below

'''
Order ID
Item
Customer
Status
Tracking
Email
ORD-201
Butter Chicken
Priya Nair
Out for Delivery
SS201TRK
priya@example.com
ORD-202
Margherita Pizza
Arjun Mehta
Placed
SS202TRK
arjun@example.com
ORD-203
Cheeseburger
Sneha Roy
Preparing
SS203TRK
sneha@example.com
ORD-204
Buddha Bowl
Rahul Das
Delivered
SS204TRK
rahul@example.com
ORD-205
Paneer Tikka
Kavya Sharma
Placed
SS205TRK
kavya@example.com


'''
orders = {
    1: {
        "order_id": 1,
        "item_id": 101,
        "item_name": "Chocolate Chip Cookie",
        "customer_name": "John Doe",
        "customer_email": "john.doe@example.com",
        "status": "Delivered",
        "price": 2.99,
        "order_date": "2024-06-01",
        "estimated_delivery": "2024-06-03",
        "tracking_id": "TRACK12345"
    },
    2: {
        "order_id": 2,
        "item_id": 102,
        "item_name": "Blueberry Muffin",
        "customer_name": "Jane Smith",
        "customer_email": "jane.smith@example.com",
        "status": "Shipped",
        "price": 3.49,
        "order_date": "2024-06-02",
        "estimated_delivery": "2024-06-04",
        "tracking_id": "TRACK12346"
    }
}