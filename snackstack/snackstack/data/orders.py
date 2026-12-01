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
    "ORD-201": {
        "order_id": "ORD-201",
        "item_id": 103,
        "item_name": "Butter Chicken",
        "customer_name": "Priya Nair",
        "customer_email": "priya@example.com",
        "status": "Out for Delivery",
        "price": 379,
        "order_date": "2026-11-30",
        "estimated_delivery": "2026-11-30",
        "tracking_id": "SS201TRK",
    },
    "ORD-202": {
        "order_id": "ORD-202",
        "item_id": 101,
        "item_name": "Margherita Pizza",
        "customer_name": "Arjun Mehta",
        "customer_email": "arjun@example.com",
        "status": "Placed",
        "price": 299,
        "order_date": "2026-11-30",
        "estimated_delivery": "2026-11-30",
        "tracking_id": "SS202TRK",
    },
    "ORD-203": {
        "order_id": "ORD-203",
        "item_id": 105,
        "item_name": "Cheeseburger",
        "customer_name": "Sneha Roy",
        "customer_email": "sneha@example.com",
        "status": "Preparing",
        "price": 259,
        "order_date": "2026-11-30",
        "estimated_delivery": "2026-11-30",
        "tracking_id": "SS203TRK",
    },
    "ORD-204": {
        "order_id": "ORD-204",
        "item_id": 104,
        "item_name": "Buddha Bowl",
        "customer_name": "Rahul Das",
        "customer_email": "rahul@example.com",
        "status": "Delivered",
        "price": 319,
        "order_date": "2026-11-29",
        "estimated_delivery": "2026-11-29",
        "tracking_id": "SS204TRK",
    },
    "ORD-205": {
        "order_id": "ORD-205",
        "item_id": 106,
        "item_name": "Paneer Tikka",
        "customer_name": "Kavya Sharma",
        "customer_email": "kavya@example.com",
        "status": "Placed",
        "price": 199,
        "order_date": "2026-11-30",
        "estimated_delivery": "2026-11-30",
        "tracking_id": "SS205TRK",
    },
}