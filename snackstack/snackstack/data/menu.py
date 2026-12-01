# create the list of dictionaries for menu items with item_id, item_name, category, cuisine, description, price, dietary_tags, rating and availability as keys using the menu data provided in the comment block below
# Menu Items
'''
Dish
Cuisine
Price
Rating
Dietary
Description
Margherita Pizza
Italian
299
4.7
Veg
Classic thin crust with tomato, mozzarella, basil
Vegan Pasta Primavera
Italian
349
4.5
Vegan
Penne with seasonal vegetables, olive oil, garlic
Butter Chicken
Indian
379
4.9
GF
Creamy tomato curry with tender chicken and naan
Vegan Buddha Bowl
Fusion
319
4.6
Vegan/GF
Quinoa, chickpeas, avocado, greens, tahini
Classic Cheeseburger
American
259
4.4
None
Beef patty, cheddar, lettuce, tomato, brioche bun
Paneer Tikka
Indian
199
4.8
Veg/GF
Tandoor-grilled cottage cheese with peppers
Aglio e Olio
Italian
279
4.5
Vegan
Spaghetti with garlic, chilli, olive oil, parsley
Mango Lassi
Indian
99
4.7
Veg/GF
Blended yogurt with Alphonso mango, cardamom

'''

menu = [
    {
        "item_id": 101,
        "item_name": "Chocolate Chip Cookie",
        "category": "Dessert",
        "cuisine": "American",
        "description": "Classic chocolate chip cookie",
        "price": 2.99,
        "dietary_tags": ["Vegetarian"],
        "rating": 4.5,
        "availability": True
    },
    {
        "item_id": 102,
        "item_name": "Blueberry Muffin",
        "category": "Dessert",
        "cuisine": "American",
        "description": "Fresh blueberry muffin",
        "price": 3.49,
        "dietary_tags": ["Vegetarian"],
        "rating": 4.7,
        "availability": True
    }
]