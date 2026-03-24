"""
Seed script: adds demo menu items to any restaurant already in the DB.
Run after at least one restaurant has been cached via the /api/v1/restaurants endpoint.
Usage: python seed_menu.py
"""
import sys
sys.path.insert(0, ".")

from app.database import SessionLocal, create_tables
from app.models.restaurant import Restaurant
from app.models.menu_item import MenuItem

SAMPLE_MENUS = {
    "Pizza": [
        {"name": "Margherita Pizza", "description": "Fresh tomato sauce, mozzarella, basil", "price": 14.99, "category": "Pizza", "ingredients": "Flour, tomato sauce, mozzarella, basil, olive oil", "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80"},
        {"name": "Pepperoni Pizza", "description": "Classic with pepperoni and mozzarella", "price": 16.99, "category": "Pizza", "ingredients": "Flour, tomato sauce, mozzarella, pepperoni", "image_url": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=400&q=80"},
        {"name": "BBQ Chicken Pizza", "description": "Grilled chicken, BBQ sauce, red onion", "price": 18.99, "category": "Pizza", "ingredients": "Flour, BBQ sauce, chicken, red onion, mozzarella", "image_url": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&q=80"},
        {"name": "Garden Salad", "description": "Mixed greens, cherry tomatoes, croutons", "price": 8.99, "category": "Salads", "ingredients": "Romaine, cherry tomatoes, cucumber, croutons, vinaigrette", "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80"},
        {"name": "Tiramisu", "description": "Classic Italian dessert", "price": 7.99, "category": "Desserts", "ingredients": "Mascarpone, espresso, ladyfingers, cocoa powder", "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&q=80"},
    ],
    "Burgers": [
        {"name": "Classic Burger", "description": "8oz beef patty, lettuce, tomato, pickles", "price": 13.99, "category": "Burgers", "ingredients": "Beef, brioche bun, lettuce, tomato, pickles, onion, ketchup, mustard", "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80"},
        {"name": "Double Smash Burger", "description": "Two smashed patties, American cheese, special sauce", "price": 16.99, "category": "Burgers", "ingredients": "Beef, American cheese, special sauce, brioche bun", "image_url": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=400&q=80"},
        {"name": "Crispy Chicken Sandwich", "description": "Fried chicken breast, coleslaw, pickles", "price": 14.99, "category": "Sandwiches", "ingredients": "Chicken breast, buttermilk breading, coleslaw, pickles, brioche bun", "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80"},
        {"name": "Loaded Fries", "description": "Crispy fries with cheese sauce, bacon, jalapeños", "price": 9.99, "category": "Sides", "ingredients": "Potatoes, cheese sauce, bacon, jalapeños, sour cream", "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80"},
        {"name": "Milkshake", "description": "Thick and creamy — vanilla, chocolate, or strawberry", "price": 6.99, "category": "Drinks", "ingredients": "Ice cream, milk, flavoring", "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80"},
    ],
    "default": [
        {"name": "House Special", "description": "Chef's daily special", "price": 15.99, "category": "Mains", "ingredients": "Ask server for today's ingredients", "image_url": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=400&q=80"},
        {"name": "Soup of the Day", "description": "Freshly made daily", "price": 7.99, "category": "Starters", "ingredients": "Seasonal vegetables, broth, herbs", "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80"},
        {"name": "Caesar Salad", "description": "Romaine, parmesan, croutons, Caesar dressing", "price": 11.99, "category": "Salads", "ingredients": "Romaine lettuce, parmesan, croutons, anchovies, Caesar dressing", "image_url": "https://images.unsplash.com/photo-1551248429-40975aa4de74?w=400&q=80"},
        {"name": "Grilled Salmon", "description": "Atlantic salmon with seasonal vegetables", "price": 24.99, "category": "Mains", "ingredients": "Salmon, lemon, herbs, seasonal vegetables, butter", "image_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&q=80"},
        {"name": "Chocolate Lava Cake", "description": "Warm chocolate cake with molten center", "price": 8.99, "category": "Desserts", "ingredients": "Dark chocolate, butter, eggs, flour, sugar, vanilla", "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80"},
        {"name": "Sparkling Water", "description": "750ml", "price": 3.99, "category": "Drinks", "ingredients": "Carbonated water", "image_url": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&q=80"},
    ]
}


def seed():
    create_tables()
    db = SessionLocal()
    try:
        restaurants = db.query(Restaurant).all()
        if not restaurants:
            print("No restaurants found. Search for restaurants via the API first, then re-run this script.")
            return

        count = 0
        for restaurant in restaurants:
            existing = db.query(MenuItem).filter(MenuItem.restaurant_id == restaurant.id).count()
            if existing > 0:
                print(f"  Skipping {restaurant.name} — already has {existing} menu items")
                continue

            food_type = restaurant.food_type or "default"
            menu_items = SAMPLE_MENUS.get(food_type, SAMPLE_MENUS["default"])

            for item_data in menu_items:
                item = MenuItem(restaurant_id=restaurant.id, **item_data, is_available=True)
                db.add(item)
                count += 1

            print(f"  Seeded {len(menu_items)} items for: {restaurant.name}")

        db.commit()
        print(f"\nDone! Added {count} menu items total.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
