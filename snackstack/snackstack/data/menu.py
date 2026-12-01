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
        "item_name": "Margherita Pizza",
        "category": "Main Course",
        "cuisine": "Italian",
        "description": "Classic thin crust with tomato, mozzarella, basil",
        "price": 299,
        "dietary_tags": ["Veg"],
        "rating": 4.7,
        "availability": True,
    },
    {
        "item_id": 102,
        "item_name": "Vegan Pasta Primavera",
        "category": "Main Course",
        "cuisine": "Italian",
        "description": "Penne with seasonal vegetables, olive oil, garlic",
        "price": 349,
        "dietary_tags": ["Vegan"],
        "rating": 4.5,
        "availability": True,
    },
    {
        "item_id": 103,
        "item_name": "Butter Chicken",
        "category": "Main Course",
        "cuisine": "Indian",
        "description": "Creamy tomato curry with tender chicken and naan",
        "price": 379,
        "dietary_tags": ["GF"],
        "rating": 4.9,
        "availability": True,
    },
    {
        "item_id": 104,
        "item_name": "Vegan Buddha Bowl",
        "category": "Main Course",
        "cuisine": "Fusion",
        "description": "Quinoa, chickpeas, avocado, greens, tahini",
        "price": 319,
        "dietary_tags": ["Vegan", "GF"],
        "rating": 4.6,
        "availability": True,
    },
    {
        "item_id": 105,
        "item_name": "Classic Cheeseburger",
        "category": "Main Course",
        "cuisine": "American",
        "description": "Beef patty, cheddar, lettuce, tomato, brioche bun",
        "price": 259,
        "dietary_tags": [],
        "rating": 4.4,
        "availability": True,
    },
    {
        "item_id": 106,
        "item_name": "Paneer Tikka",
        "category": "Appetizer",
        "cuisine": "Indian",
        "description": "Tandoor-grilled cottage cheese with peppers",
        "price": 199,
        "dietary_tags": ["Veg", "GF"],
        "rating": 4.8,
        "availability": True,
    },
    {
        "item_id": 107,
        "item_name": "Aglio e Olio",
        "category": "Main Course",
        "cuisine": "Italian",
        "description": "Spaghetti with garlic, chilli, olive oil, parsley",
        "price": 279,
        "dietary_tags": ["Vegan"],
        "rating": 4.5,
        "availability": True,
    },
    {
        "item_id": 108,
        "item_name": "Mango Lassi",
        "category": "Beverage",
        "cuisine": "Indian",
        "description": "Blended yogurt with Alphonso mango, cardamom",
        "price": 99,
        "dietary_tags": ["Veg", "GF"],
        "rating": 4.7,
        "availability": True,
    },
]