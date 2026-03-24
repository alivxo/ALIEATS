"""
AliEATS Full Database Seed
--------------------------
Creates 10 real restaurant chains (NYC locations with actual addresses/coords)
then attaches full menus from seed_real_menus.py data.

Run once after starting the backend:
    cd C:\ASDE\AliEATS\backend
    venv\Scripts\python seed_database.py
"""
import sys
sys.path.insert(0, ".")

from app.database import SessionLocal, create_tables
from app.models.restaurant import Restaurant
from app.models.menu_item import MenuItem
import json

# ---------------------------------------------------------------------------
# Real NYC restaurant locations with accurate coords & details
# ---------------------------------------------------------------------------
RESTAURANTS = [
    {
        "google_place_id": "seed_mcdonalds_nyc",
        "name": "McDonald's",
        "address": "160 Broadway, New York, NY 10038",
        "latitude": 40.7089, "longitude": -74.0119,
        "phone": "+1 (212) 385-2063",
        "website": "https://www.mcdonalds.com",
        "food_type": "Burgers",
        "price_level": 1,
        "rating": 3.8,
        "total_ratings": 4210,
        "photo_reference": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: Open 24 hours", "Tuesday: Open 24 hours", "Wednesday: Open 24 hours",
            "Thursday: Open 24 hours", "Friday: Open 24 hours",
            "Saturday: Open 24 hours", "Sunday: Open 24 hours"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_dominos_nyc",
        "name": "Domino's Pizza",
        "address": "353 Flatbush Ave, Brooklyn, NY 11238",
        "latitude": 40.6735, "longitude": -73.9665,
        "phone": "+1 (718) 622-7100",
        "website": "https://www.dominos.com",
        "food_type": "Pizza",
        "price_level": 1,
        "rating": 3.9,
        "total_ratings": 2890,
        "photo_reference": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 10:00 AM – 12:00 AM", "Tuesday: 10:00 AM – 12:00 AM",
            "Wednesday: 10:00 AM – 12:00 AM", "Thursday: 10:00 AM – 12:00 AM",
            "Friday: 10:00 AM – 1:00 AM", "Saturday: 10:00 AM – 1:00 AM",
            "Sunday: 10:00 AM – 12:00 AM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_chipotle_nyc",
        "name": "Chipotle Mexican Grill",
        "address": "55 Water St, New York, NY 10041",
        "latitude": 40.7035, "longitude": -74.0088,
        "phone": "+1 (212) 509-4800",
        "website": "https://www.chipotle.com",
        "food_type": "Mexican",
        "price_level": 2,
        "rating": 4.1,
        "total_ratings": 3670,
        "photo_reference": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 10:45 AM – 10:00 PM", "Tuesday: 10:45 AM – 10:00 PM",
            "Wednesday: 10:45 AM – 10:00 PM", "Thursday: 10:45 AM – 10:00 PM",
            "Friday: 10:45 AM – 11:00 PM", "Saturday: 10:45 AM – 11:00 PM",
            "Sunday: 10:45 AM – 10:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_pandaexpress_nyc",
        "name": "Panda Express",
        "address": "1350 Avenue of the Americas, New York, NY 10019",
        "latitude": 40.7635, "longitude": -73.9815,
        "phone": "+1 (212) 397-7763",
        "website": "https://www.pandaexpress.com",
        "food_type": "Chinese",
        "price_level": 1,
        "rating": 4.0,
        "total_ratings": 2145,
        "photo_reference": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 9:30 AM – 9:30 PM", "Tuesday: 9:30 AM – 9:30 PM",
            "Wednesday: 9:30 AM – 9:30 PM", "Thursday: 9:30 AM – 9:30 PM",
            "Friday: 9:30 AM – 10:00 PM", "Saturday: 9:30 AM – 10:00 PM",
            "Sunday: 10:00 AM – 9:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_shakeshack_nyc",
        "name": "Shake Shack",
        "address": "691 8th Ave, New York, NY 10036",
        "latitude": 40.7580, "longitude": -73.9893,
        "phone": "+1 (646) 435-0135",
        "website": "https://www.shakeshack.com",
        "food_type": "Burgers",
        "price_level": 2,
        "rating": 4.4,
        "total_ratings": 5820,
        "photo_reference": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 11:00 AM – 11:00 PM", "Tuesday: 11:00 AM – 11:00 PM",
            "Wednesday: 11:00 AM – 11:00 PM", "Thursday: 11:00 AM – 11:00 PM",
            "Friday: 11:00 AM – 12:00 AM", "Saturday: 11:00 AM – 12:00 AM",
            "Sunday: 11:00 AM – 11:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_subway_nyc",
        "name": "Subway",
        "address": "521 5th Ave, New York, NY 10175",
        "latitude": 40.7540, "longitude": -73.9800,
        "phone": "+1 (212) 557-7827",
        "website": "https://www.subway.com",
        "food_type": "Sandwiches",
        "price_level": 1,
        "rating": 3.7,
        "total_ratings": 1980,
        "photo_reference": "https://images.unsplash.com/photo-1554433607-66b5efe9d304?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 7:00 AM – 10:00 PM", "Tuesday: 7:00 AM – 10:00 PM",
            "Wednesday: 7:00 AM – 10:00 PM", "Thursday: 7:00 AM – 10:00 PM",
            "Friday: 7:00 AM – 10:00 PM", "Saturday: 8:00 AM – 9:00 PM",
            "Sunday: 8:00 AM – 9:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_chickfila_nyc",
        "name": "Chick-fil-A",
        "address": "1000 6th Ave, New York, NY 10018",
        "latitude": 40.7484, "longitude": -73.9920,
        "phone": "+1 (212) 382-3040",
        "website": "https://www.chick-fil-a.com",
        "food_type": "Chicken",
        "price_level": 2,
        "rating": 4.6,
        "total_ratings": 7340,
        "photo_reference": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 6:30 AM – 10:00 PM", "Tuesday: 6:30 AM – 10:00 PM",
            "Wednesday: 6:30 AM – 10:00 PM", "Thursday: 6:30 AM – 10:00 PM",
            "Friday: 6:30 AM – 10:00 PM", "Saturday: 6:30 AM – 10:00 PM",
            "Sunday: Closed"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_panera_nyc",
        "name": "Panera Bread",
        "address": "1 Penn Plaza, New York, NY 10119",
        "latitude": 40.7506, "longitude": -73.9935,
        "phone": "+1 (212) 629-0811",
        "website": "https://www.panerabread.com",
        "food_type": "Cafe",
        "price_level": 2,
        "rating": 4.2,
        "total_ratings": 3150,
        "photo_reference": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 6:00 AM – 9:00 PM", "Tuesday: 6:00 AM – 9:00 PM",
            "Wednesday: 6:00 AM – 9:00 PM", "Thursday: 6:00 AM – 9:00 PM",
            "Friday: 6:00 AM – 9:00 PM", "Saturday: 7:00 AM – 8:00 PM",
            "Sunday: 7:00 AM – 8:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_olivegarden_nyc",
        "name": "Olive Garden",
        "address": "2 Times Square, New York, NY 10036",
        "latitude": 40.7562, "longitude": -73.9869,
        "phone": "+1 (212) 333-3254",
        "website": "https://www.olivegarden.com",
        "food_type": "Italian",
        "price_level": 2,
        "rating": 4.0,
        "total_ratings": 4880,
        "photo_reference": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 11:00 AM – 11:00 PM", "Tuesday: 11:00 AM – 11:00 PM",
            "Wednesday: 11:00 AM – 11:00 PM", "Thursday: 11:00 AM – 11:00 PM",
            "Friday: 11:00 AM – 12:00 AM", "Saturday: 11:00 AM – 12:00 AM",
            "Sunday: 11:00 AM – 11:00 PM"
        ]),
        "is_open_now": True,
    },
    {
        "google_place_id": "seed_starbucks_nyc",
        "name": "Starbucks",
        "address": "1585 Broadway, New York, NY 10036",
        "latitude": 40.7594, "longitude": -73.9847,
        "phone": "+1 (212) 247-2401",
        "website": "https://www.starbucks.com",
        "food_type": "Cafe",
        "price_level": 2,
        "rating": 4.2,
        "total_ratings": 6120,
        "photo_reference": "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=600&q=80",
        "opening_hours_json": json.dumps([
            "Monday: 5:00 AM – 10:00 PM", "Tuesday: 5:00 AM – 10:00 PM",
            "Wednesday: 5:00 AM – 10:00 PM", "Thursday: 5:00 AM – 10:00 PM",
            "Friday: 5:00 AM – 10:30 PM", "Saturday: 6:00 AM – 10:30 PM",
            "Sunday: 6:00 AM – 9:30 PM"
        ]),
        "is_open_now": True,
    },
]

# ---------------------------------------------------------------------------
# Full menu data (actual items, real prices as of 2025/2026)
# ---------------------------------------------------------------------------
MENUS = {
    "seed_mcdonalds_nyc": [
        # Burgers
        {"name": "Big Mac", "description": "Two 100% beef patties, special sauce, lettuce, American cheese, pickles, onions on a sesame seed bun.", "price": 5.99, "category": "Burgers", "ingredients": "Beef patties, Big Mac sauce, shredded lettuce, American cheese, pickle slices, minced onion, sesame seed bun", "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80"},
        {"name": "Quarter Pounder with Cheese", "description": "Fresh beef, two slices of melty American cheese, slivered onions, tangy pickles, ketchup and mustard.", "price": 6.49, "category": "Burgers", "ingredients": "Fresh beef, American cheese (x2), pickles, onions, ketchup, mustard, sesame seed bun", "image_url": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=400&q=80"},
        {"name": "McDouble", "description": "Two beef patties, pickles, onions, ketchup, mustard, and one slice of American cheese.", "price": 3.49, "category": "Burgers", "ingredients": "Beef patties (x2), American cheese, pickles, onions, ketchup, mustard, regular bun", "image_url": "https://images.unsplash.com/photo-1586816001966-79b736744398?w=400&q=80"},
        # Chicken
        {"name": "McChicken", "description": "A juicy chicken patty with creamy mayo and crispy shredded lettuce on a toasted bun.", "price": 3.49, "category": "Chicken", "ingredients": "Crispy chicken patty, mayonnaise, shredded lettuce, toasted bun", "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80"},
        {"name": "Crispy Chicken Sandwich", "description": "Southern-style crispy chicken filet with crinkle-cut pickles and butter on a toasted potato roll.", "price": 5.49, "category": "Chicken", "ingredients": "Crispy chicken filet, crinkle-cut pickles, butter, toasted potato roll", "image_url": "https://images.unsplash.com/photo-1615361200141-f45040f367be?w=400&q=80"},
        {"name": "10 Pc. McNuggets", "description": "Tender and juicy Chicken McNuggets made with all white meat chicken.", "price": 6.99, "category": "Chicken", "ingredients": "White meat chicken, water, salt, natural flavors, breading (bleached wheat flour, water, modified food starch, salt, spices)", "image_url": "https://images.unsplash.com/photo-1562967914-608f82629710?w=400&q=80"},
        # Sides
        {"name": "Medium French Fries", "description": "Our World Famous Fries — crispy, golden, perfectly salted.", "price": 3.29, "category": "Sides", "ingredients": "Potatoes, vegetable oil (canola, corn, soybean), hydrolyzed wheat, hydrolyzed milk, salt", "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80"},
        {"name": "Apple Slices", "description": "Cool, crisp, and refreshing apple slices. A feel-good addition to any meal.", "price": 1.49, "category": "Sides", "ingredients": "Apples, calcium ascorbate (to maintain freshness and color)", "image_url": "https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=400&q=80"},
        # Desserts
        {"name": "McFlurry with OREO Cookies", "description": "Creamy vanilla soft serve blended with iconic OREO cookie pieces.", "price": 4.49, "category": "Desserts", "ingredients": "Vanilla soft serve (milk, sugar, cream, nonfat milk solids, corn syrup, natural flavor, carrageenan, cellulose gum, guar gum), OREO cookie pieces", "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80"},
        # Drinks
        {"name": "Medium Soft Drink", "description": "Your choice of Coca-Cola, Sprite, Dr Pepper, Fanta Orange, Hi-C or Diet Coke. Always $1.", "price": 1.00, "category": "Drinks", "ingredients": "Carbonated water, high fructose corn syrup, caramel color, phosphoric acid, natural flavors, caffeine", "image_url": "https://images.unsplash.com/photo-1581006852262-e4307cf6283a?w=400&q=80"},
    ],

    "seed_dominos_nyc": [
        # Pizza
        {"name": "Pepperoni Pizza (Large)", "description": "Classic hand-tossed crust loaded with pepperoni and 100% real mozzarella cheese.", "price": 13.99, "category": "Pizza", "ingredients": "Pizza dough, tomato sauce, mozzarella cheese, pepperoni", "image_url": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=400&q=80"},
        {"name": "ExtravaganZZa Feast (Large)", "description": "Pepperoni, ham, Italian sausage, beef, onions, green peppers, mushrooms, black olives, extra mozzarella.", "price": 17.99, "category": "Pizza", "ingredients": "Dough, sauce, mozzarella, pepperoni, ham, Italian sausage, beef, onions, green peppers, mushrooms, black olives", "image_url": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=400&q=80"},
        {"name": "MeatZZa Feast (Large)", "description": "Ham, pepperoni, Italian sausage and beef, topped with extra mozzarella.", "price": 16.99, "category": "Pizza", "ingredients": "Dough, sauce, mozzarella (extra), pepperoni, ham, Italian sausage, beef", "image_url": "https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=400&q=80"},
        {"name": "Pacific Veggie (Large)", "description": "Roasted red peppers, spinach, onions, mushrooms, tomatoes, black olives and green olives on a garlic parmesan base.", "price": 16.99, "category": "Pizza", "ingredients": "Dough, garlic parmesan sauce, provolone, mozzarella, feta, roasted red peppers, spinach, onions, mushrooms, tomatoes, olives", "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80"},
        # Sides
        {"name": "Breadsticks (8 pc)", "description": "Oven-baked breadsticks made from fresh pizza dough, seasoned with garlic and parmesan.", "price": 7.99, "category": "Sides", "ingredients": "Pizza dough, garlic butter, parmesan, salt", "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80"},
        {"name": "Parmesan Bread Bites (16 pc)", "description": "Oven-baked bread bites made from fresh pizza dough, seasoned with garlic and Parmesan.", "price": 7.99, "category": "Sides", "ingredients": "Pizza dough, garlic, Parmesan, herbs", "image_url": "https://images.unsplash.com/photo-1585325701956-60dd9c8553bc?w=400&q=80"},
        # Chicken
        {"name": "Stuffed Cheesy Bread (8 pc)", "description": "Oven-baked breadsticks stuffed with cheese and covered with a blend of cheeses and herbs.", "price": 8.99, "category": "Chicken", "ingredients": "Pizza dough, mozzarella, American cheese, cheddar, garlic, herbs", "image_url": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&q=80"},
        {"name": "Chicken Wings (10 pc)", "description": "Oven-roasted chicken wings with your choice of sauce: BBQ, Buffalo, Mango Habanero or Plain.", "price": 11.99, "category": "Chicken", "ingredients": "Chicken wings, sauce (Buffalo/BBQ/Mango Habanero/Plain)", "image_url": "https://images.unsplash.com/photo-1527477396000-e27163b481c2?w=400&q=80"},
        # Pasta
        {"name": "Italian Sausage Marinara", "description": "Penne pasta topped with Italian sausage and robust tomato sauce, baked to perfection.", "price": 8.99, "category": "Pasta", "ingredients": "Penne pasta, Italian sausage, marinara sauce, mozzarella", "image_url": "https://images.unsplash.com/photo-1555949258-eb67b1ef0ceb?w=400&q=80"},
        # Desserts
        {"name": "Marbled Cookie Brownie", "description": "A delicious oven-baked brownie with chocolate chip cookie pieces swirled in.", "price": 7.99, "category": "Desserts", "ingredients": "Flour, butter, sugar, eggs, cocoa, chocolate chips, vanilla", "image_url": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?w=400&q=80"},
    ],

    "seed_chipotle_nyc": [
        {"name": "Burrito Bowl", "description": "Your choice of meat or sofritas with rice, beans, salsa, guac and sour cream in a bowl.", "price": 9.95, "category": "Bowls", "ingredients": "White/brown rice, black or pinto beans, choice of protein, salsa fresca, sour cream, cheese, guacamole, lettuce", "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&q=80"},
        {"name": "Chicken Burrito", "description": "A large flour tortilla filled with chicken, rice, beans, salsa, sour cream and cheese.", "price": 9.95, "category": "Burritos", "ingredients": "Flour tortilla, adobo-marinated chicken, cilantro-lime rice, black beans, pico de gallo, sour cream, shredded cheese", "image_url": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=400&q=80"},
        {"name": "Steak Burrito", "description": "Grilled chipotle-marinated steak with rice, beans, salsa, sour cream and cheese in a flour tortilla.", "price": 10.45, "category": "Burritos", "ingredients": "Flour tortilla, chipotle-marinated steak, cilantro-lime rice, pinto beans, tomatillo salsa, sour cream, cheese", "image_url": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=400&q=80"},
        {"name": "Carnitas Tacos (3)", "description": "Three crispy or soft tacos with slow-roasted carnitas, salsa, sour cream and cheese.", "price": 10.45, "category": "Tacos", "ingredients": "Flour or corn tortillas (x3), slow-roasted pork carnitas, pico de gallo, sour cream, cheese", "image_url": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?w=400&q=80"},
        {"name": "Sofritas Burrito Bowl", "description": "Organic tofu braised with chipotle chilis, roasted poblanos and a blend of aromatic spices.", "price": 9.45, "category": "Bowls", "ingredients": "Organic tofu, chipotle chilis, roasted poblano, spices, cilantro-lime rice, black beans, corn salsa", "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&q=80"},
        {"name": "Chicken Quesadilla", "description": "Flour tortilla filled with Monterey Jack cheese and grilled chicken, served with salsa and sour cream.", "price": 8.95, "category": "Quesadillas", "ingredients": "Flour tortilla, Monterey Jack cheese, adobo-marinated grilled chicken, salsa, sour cream", "image_url": "https://images.unsplash.com/photo-1599974579688-8dbdd335c77f?w=400&q=80"},
        {"name": "Guacamole & Chips", "description": "Hand-mashed Hass avocados with lime, cilantro, red onion and jalapeño.", "price": 5.35, "category": "Sides", "ingredients": "Hass avocados, lime juice, cilantro, red onion, jalapeño, kosher salt", "image_url": "https://images.unsplash.com/photo-1553909489-cd47e0907980?w=400&q=80"},
        {"name": "Chips & Queso Blanco", "description": "Warm tortilla chips with our smooth and creamy queso blanco dipping sauce.", "price": 5.80, "category": "Sides", "ingredients": "Corn tortilla chips, white American cheese, tomatillos, jalapeños, garlic, spices", "image_url": "https://images.unsplash.com/photo-1600271886742-f049cd451bba?w=400&q=80"},
        {"name": "Izze Clementine", "description": "Sparkling fruit juice made with real fruit juice and sparkling water. No added sugars.", "price": 2.95, "category": "Drinks", "ingredients": "Sparkling water, clementine juice", "image_url": "https://images.unsplash.com/photo-1544145945-f90425340c7e?w=400&q=80"},
    ],

    "seed_pandaexpress_nyc": [
        {"name": "2-Entree Plate", "description": "Your choice of any 2 entrees with a side of fried rice, chow mein, or steamed rice.", "price": 11.40, "category": "Plates", "ingredients": "Choice of 2 entrees + 1 side (fried rice, chow mein, or steamed rice)", "image_url": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=400&q=80"},
        {"name": "Orange Chicken", "description": "Crispy chicken wok-tossed in a sweet and spicy orange sauce. Panda's #1 best-seller.", "price": 6.20, "category": "Entrees", "ingredients": "Chicken breast, orange sauce (orange juice, soy sauce, sugar, ginger, chili flakes), garlic, green onion", "image_url": "https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?w=400&q=80"},
        {"name": "Beijing Beef", "description": "Crispy beef, bell peppers and onions in a sweet-tangy sauce with just a touch of heat.", "price": 6.20, "category": "Entrees", "ingredients": "Beef strips, red bell pepper, onion, sweet chili sauce, soy sauce, garlic", "image_url": "https://images.unsplash.com/photo-1600335895229-6e75511892c8?w=400&q=80"},
        {"name": "Honey Walnut Shrimp", "description": "Large tempura shrimp, wok-tossed in a honey sauce and topped with glazed walnuts.", "price": 7.20, "category": "Entrees", "ingredients": "Shrimp, tempura batter, honey sauce (mayo, honey, condensed milk), glazed walnuts, broccoli", "image_url": "https://images.unsplash.com/photo-1616645258469-ec681c17f3ee?w=400&q=80"},
        {"name": "Kung Pao Chicken", "description": "A Sichuan-inspired dish with chicken, peanuts, vegetables and chili peppers.", "price": 6.20, "category": "Entrees", "ingredients": "Chicken breast, peanuts, zucchini, red bell pepper, dried chili peppers, soy sauce, Sichuan peppercorn", "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80"},
        {"name": "Mushroom Chicken", "description": "Light and savory chicken with mushrooms, zucchini and carrots in a ginger soy sauce.", "price": 6.20, "category": "Entrees", "ingredients": "Chicken breast, mushrooms, zucchini, carrots, ginger, soy sauce, oyster sauce", "image_url": "https://images.unsplash.com/photo-1432139555190-58524dae6a55?w=400&q=80"},
        {"name": "Chow Mein", "description": "Stir-fried wheat noodles with onions, celery and cabbage in a savory soy sauce.", "price": 4.40, "category": "Sides", "ingredients": "Wheat noodles, onions, celery, cabbage, soy sauce, vegetable oil", "image_url": "https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=400&q=80"},
        {"name": "Fried Rice", "description": "Prepared steamed white rice with egg, peas, carrots and soy sauce.", "price": 4.40, "category": "Sides", "ingredients": "Steamed white rice, eggs, peas, carrots, green onion, soy sauce", "image_url": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=400&q=80"},
        {"name": "Cream Cheese Rangoon (3 pc)", "description": "Crispy wontons filled with cream cheese and hints of garlic and green onion.", "price": 2.35, "category": "Appetizers", "ingredients": "Wonton wrappers, cream cheese, garlic powder, green onions", "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80"},
        {"name": "Apple Pie Roll (2 pc)", "description": "Flaky pastry filled with warm cinnamon apples — a classic dessert reimagined.", "price": 2.35, "category": "Desserts", "ingredients": "Pastry shell, apples, cinnamon sugar, butter", "image_url": "https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=400&q=80"},
    ],

    "seed_shakeshack_nyc": [
        {"name": "ShackBurger", "description": "Cheeseburger topped with ShackSauce, lettuce, tomato and pickles. A Shake Shack classic.", "price": 8.29, "category": "Burgers", "ingredients": "Angus beef patty, American cheese, ShackSauce (mayo, ketchup, mustard, pickle brine), lettuce, tomato, pickles, potato bun", "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80"},
        {"name": "SmokeShack", "description": "All-natural Angus beef, chopped cherry pepper relish, ShackSauce and applewood smoked bacon.", "price": 10.09, "category": "Burgers", "ingredients": "Angus beef patty, American cheese, applewood smoked bacon, cherry pepper relish, ShackSauce, potato bun", "image_url": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=400&q=80"},
        {"name": "'Shroom Burger", "description": "Crispy-fried portobello mushroom filled with muenster and cheddar cheeses, with lettuce, tomato, and ShackSauce.", "price": 9.99, "category": "Burgers", "ingredients": "Fried portobello mushroom, muenster cheese, cheddar cheese, ShackSauce, lettuce, tomato, potato bun", "image_url": "https://images.unsplash.com/photo-1571091718767-18b5b1457add?w=400&q=80"},
        {"name": "Chicken Shack", "description": "Crispy all-natural chicken breast with lettuce, pickles and buttermilk herb mayo.", "price": 9.39, "category": "Chicken", "ingredients": "Crispy chicken breast, pickles, shredded lettuce, buttermilk herb mayo, potato bun", "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80"},
        {"name": "Crinkle Cut Fries", "description": "Classic crinkle-cut fries — crispy on the outside, fluffy on the inside.", "price": 3.99, "category": "Sides", "ingredients": "Potatoes, vegetable oil, salt", "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80"},
        {"name": "Cheese Fries", "description": "Crinkle-cut fries topped with a rich Shack-made cheese sauce.", "price": 5.49, "category": "Sides", "ingredients": "Crinkle-cut potatoes, Shack cheese sauce (cheddar, American cheese, cream, spices), salt", "image_url": "https://images.unsplash.com/photo-1576107232684-1279f8042bce?w=400&q=80"},
        {"name": "Vanilla Shake", "description": "100% all-natural Häagen-Dazs vanilla ice cream blended into a thick, creamy shake.", "price": 7.99, "category": "Shakes", "ingredients": "Häagen-Dazs vanilla ice cream (cream, skim milk, sugar, egg yolks, vanilla extract), milk", "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80"},
        {"name": "Chocolate Shake", "description": "Rich chocolate Häagen-Dazs ice cream blended into a decadent, thick shake.", "price": 7.99, "category": "Shakes", "ingredients": "Häagen-Dazs chocolate ice cream (cream, skim milk, sugar, cocoa, egg yolks), milk", "image_url": "https://images.unsplash.com/photo-1545958770-a14a85e5ac92?w=400&q=80"},
        {"name": "Double ShackBurger", "description": "Two juicy all-natural Angus beef patties with American cheese, ShackSauce, lettuce, tomato and pickles.", "price": 12.09, "category": "Burgers", "ingredients": "2x Angus beef patties, American cheese (x2), ShackSauce, lettuce, tomato, pickles, potato bun", "image_url": "https://images.unsplash.com/photo-1594212699903-ec8a3eca50f5?w=400&q=80"},
    ],

    "seed_subway_nyc": [
        {"name": "Italian B.M.T. (Footlong)", "description": "Genoa salami, spicy pepperoni and ham with your choice of veggies and condiments.", "price": 12.49, "category": "Subs", "ingredients": "Genoa salami, spicy pepperoni, Black Forest ham, your choice of cheese, vegetables and condiments on your choice of bread", "image_url": "https://images.unsplash.com/photo-1554433607-66b5efe9d304?w=400&q=80"},
        {"name": "Subway Club (Footlong)", "description": "Roast beef, turkey breast and Black Forest ham with your choice of veggies and condiments.", "price": 12.99, "category": "Subs", "ingredients": "Roast beef, turkey breast, Black Forest ham, your choice of cheese and veggies on your choice of bread", "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80"},
        {"name": "Tuna (6-inch)", "description": "Tuna mixed with creamy mayo, topped with your choice of crisp veggies.", "price": 7.49, "category": "Subs", "ingredients": "Tuna, mayo, your choice of vegetables and condiments on your choice of bread", "image_url": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=400&q=80"},
        {"name": "Meatball Marinara (Footlong)", "description": "Hearty meatballs smothered in marinara sauce with your choice of veggies and cheese.", "price": 11.49, "category": "Subs", "ingredients": "Beef and pork meatballs, marinara sauce, mozzarella, your choice of vegetables and bread", "image_url": "https://images.unsplash.com/photo-1555949258-eb67b1ef0ceb?w=400&q=80"},
        {"name": "Veggie Delite (Footlong)", "description": "Load up on garden-fresh veggies with your choice of cheese, dressings and condiments.", "price": 9.99, "category": "Subs", "ingredients": "Lettuce, tomatoes, cucumbers, green peppers, red onions, olives, pickles, your choice of cheese and dressings", "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80"},
        {"name": "Rotisserie-Style Chicken (Footlong)", "description": "Tender, shredded rotisserie-style chicken with your choice of veggies and condiments.", "price": 13.49, "category": "Subs", "ingredients": "Rotisserie-style chicken, your choice of vegetables, cheese, and dressings on your choice of bread", "image_url": "https://images.unsplash.com/photo-1432139555190-58524dae6a55?w=400&q=80"},
        {"name": "Chocolate Chip Cookie", "description": "Freshly baked soft chocolate chip cookie.", "price": 1.49, "category": "Desserts", "ingredients": "Enriched flour, butter, sugar, chocolate chips, eggs, vanilla, baking soda, salt", "image_url": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=400&q=80"},
        {"name": "Fountain Drink (30 oz)", "description": "Your choice of fountain soft drink.", "price": 2.49, "category": "Drinks", "ingredients": "Carbonated water, sweetener, natural and artificial flavors", "image_url": "https://images.unsplash.com/photo-1581006852262-e4307cf6283a?w=400&q=80"},
    ],

    "seed_chickfila_nyc": [
        {"name": "Chick-fil-A Chicken Sandwich", "description": "A boneless breast of chicken, seasoned to perfection, freshly breaded and pressure cooked in 100% refined peanut oil.", "price": 6.09, "category": "Sandwiches", "ingredients": "Chicken breast, seasoning (salt, pepper, paprika), flour breading, dill pickle chips, toasted buttered bun", "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80"},
        {"name": "Deluxe Chicken Sandwich", "description": "A boneless breast of chicken with Colby-Jack cheese, lettuce, tomato and pickles.", "price": 7.35, "category": "Sandwiches", "ingredients": "Chicken breast, Colby-Jack cheese, lettuce, tomato, dill pickle chips, toasted multigrain bun", "image_url": "https://images.unsplash.com/photo-1615361200141-f45040f367be?w=400&q=80"},
        {"name": "Spicy Deluxe Sandwich", "description": "Spicy chicken breast with Colby-Jack cheese, lettuce, tomato and pickles on a multigrain bun.", "price": 7.55, "category": "Sandwiches", "ingredients": "Spicy seasoned chicken breast, Colby-Jack cheese, lettuce, tomato, pickles, multigrain bun", "image_url": "https://images.unsplash.com/photo-1562967914-608f82629710?w=400&q=80"},
        {"name": "Chick-n-Strips (4 pc)", "description": "Tenderloin strips seasoned, freshly breaded and pressure cooked in 100% refined peanut oil.", "price": 9.55, "category": "Chicken", "ingredients": "Chicken tenderloins, seasoning, flour breading, peanut oil", "image_url": "https://images.unsplash.com/photo-1527477396000-e27163b481c2?w=400&q=80"},
        {"name": "Nuggets (8 pc)", "description": "Bite-sized pieces of chicken breast pressure cooked in 100% refined peanut oil.", "price": 6.49, "category": "Chicken", "ingredients": "Chicken breast pieces, seasoning, flour breading, peanut oil", "image_url": "https://images.unsplash.com/photo-1562967914-608f82629710?w=400&q=80"},
        {"name": "Waffle Potato Fries (Medium)", "description": "Waffle-cut potatoes cooked in canola oil, lightly salted — crispy on the outside, fluffy inside.", "price": 3.85, "category": "Sides", "ingredients": "Potatoes, canola oil, salt", "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80"},
        {"name": "Mac & Cheese", "description": "Creamy macaroni and cheese made with a blend of cheeses including Parmesan.", "price": 4.29, "category": "Sides", "ingredients": "Macaroni pasta, cheddar cheese, Parmesan, Romano, cream, butter, salt, pepper", "image_url": "https://images.unsplash.com/photo-1612182397000-a9b5b5b2f4cd?w=400&q=80"},
        {"name": "Peach Milkshake", "description": "Hand-spun milkshake made with IceDream and peach syrup, topped with whipped cream.", "price": 5.25, "category": "Shakes", "ingredients": "IceDream (milk, cream, sugar, vanilla), peach syrup, whipped cream", "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80"},
        {"name": "Lemonade (Large)", "description": "Freshly prepared each day from three simple ingredients: real lemon juice, water and cane sugar.", "price": 4.35, "category": "Drinks", "ingredients": "Lemon juice, water, cane sugar", "image_url": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=400&q=80"},
    ],

    "seed_panera_nyc": [
        {"name": "Broccoli Cheddar Soup (Bowl)", "description": "Fresh broccoli and veggies slow-simmered in a velvety cheddar cheese broth. A Panera classic.", "price": 8.99, "category": "Soups", "ingredients": "Broccoli, cheddar cheese, onions, carrots, cream, chicken broth, spices", "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80"},
        {"name": "French Onion Soup (Bowl)", "description": "Sweet caramelized onions slow-simmered in savory broth, topped with Gruyère cheese crouton.", "price": 8.99, "category": "Soups", "ingredients": "Caramelized onions, beef broth, Gruyère cheese, bread crouton, thyme", "image_url": "https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?w=400&q=80"},
        {"name": "Chicken Frontega Panini", "description": "Smoked, pulled chicken with mozzarella, tomatoes, red onions and chipotle mayo on Focaccia.", "price": 12.99, "category": "Sandwiches", "ingredients": "Smoked pulled chicken, fresh mozzarella, tomatoes, red onion, chipotle mayo, Focaccia bread", "image_url": "https://images.unsplash.com/photo-1554433607-66b5efe9d304?w=400&q=80"},
        {"name": "Bacon Turkey Bravo Sandwich", "description": "Smoked turkey breast and bacon with emerald greens, tomatoes and Signature sauce on Tomato Basil bread.", "price": 12.99, "category": "Sandwiches", "ingredients": "Smoked turkey breast, bacon, tomatoes, emerald greens, Signature sauce, Tomato Basil bread", "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80"},
        {"name": "Green Goddess Cobb Salad with Chicken", "description": "Chicken, avocado, hard-boiled eggs, bacon, tomatoes and romaine with Green Goddess dressing.", "price": 13.49, "category": "Salads", "ingredients": "Romaine, grilled chicken, avocado, hard-boiled egg, bacon, tomatoes, cucumber, Green Goddess dressing", "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80"},
        {"name": "Mac & Cheese (Bowl)", "description": "Freshly made with tender pasta shells and a creamy white cheddar sauce.", "price": 9.99, "category": "Pasta", "ingredients": "Shell pasta, white cheddar sauce (white cheddar, cream, butter, flour), salt, pepper", "image_url": "https://images.unsplash.com/photo-1612182397000-a9b5b5b2f4cd?w=400&q=80"},
        {"name": "Cinnamon Crunch Bagel", "description": "Our most popular bagel — sweet cinnamon and sugar crunch topping with cinnamon swirled inside.", "price": 2.19, "category": "Bakery", "ingredients": "Enriched flour, cinnamon, sugar, butter, yeast, salt, eggs", "image_url": "https://images.unsplash.com/photo-1586444248902-2f64eddc13df?w=400&q=80"},
        {"name": "Chocolate Chip Cookie", "description": "Soft-baked with semi-sweet chocolate chips. Baked fresh every day.", "price": 2.99, "category": "Bakery", "ingredients": "Enriched flour, butter, sugar, chocolate chips, eggs, vanilla, baking soda", "image_url": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=400&q=80"},
        {"name": "Frozen Lemonade", "description": "Real lemon juice blended into a refreshing frozen drink with a hint of sweetness.", "price": 5.49, "category": "Drinks", "ingredients": "Lemon juice, water, cane sugar, ice", "image_url": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=400&q=80"},
    ],

    "seed_olivegarden_nyc": [
        {"name": "Fettuccine Alfredo", "description": "Creamy parmesan Alfredo sauce served over fresh fettuccine. Add chicken or shrimp.", "price": 18.99, "category": "Pasta", "ingredients": "Fettuccine pasta, heavy cream, Parmesan Reggiano, butter, garlic, black pepper", "image_url": "https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=400&q=80"},
        {"name": "Spaghetti with Meat Sauce", "description": "Spaghetti noodles with slow-simmered meat sauce of ground beef and Italian sausage.", "price": 16.99, "category": "Pasta", "ingredients": "Spaghetti, ground beef, Italian sausage, tomatoes, garlic, basil, oregano, olive oil", "image_url": "https://images.unsplash.com/photo-1555949258-eb67b1ef0ceb?w=400&q=80"},
        {"name": "Chicken Parmigiana", "description": "Lightly breaded chicken breast topped with marinara and melted Italian cheeses, served with pasta.", "price": 22.99, "category": "Classics", "ingredients": "Chicken breast, breadcrumbs, Parmesan, mozzarella, marinara sauce, spaghetti", "image_url": "https://images.unsplash.com/photo-1432139555190-58524dae6a55?w=400&q=80"},
        {"name": "Tour of Italy", "description": "Homemade lasagna, lightly breaded chicken parmigiana and creamy fettuccine Alfredo.", "price": 24.99, "category": "Classics", "ingredients": "Lasagna (beef, ricotta, mozzarella, marinara), chicken Parmigiana, fettuccine Alfredo", "image_url": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=400&q=80"},
        {"name": "Shrimp Scampi", "description": "Sautéed shrimp in a garlic butter white wine sauce tossed with angel hair pasta.", "price": 21.99, "category": "Seafood", "ingredients": "Shrimp, angel hair pasta, butter, white wine, garlic, lemon, parsley, red pepper flakes", "image_url": "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400&q=80"},
        {"name": "Unlimited Soup, Salad & Breadsticks", "description": "Choose from Zuppa Toscana, Pasta e Fagioli, Chicken Gnocchi, or Minestrone. Unlimited refills.", "price": 14.99, "category": "Soups & Salads", "ingredients": "House salad (romaine, croutons, black olives, pepperoncini, dressing) + unlimited soup + unlimited breadsticks", "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80"},
        {"name": "Zuppa Toscana", "description": "Spicy sausage, fresh kale and russet potatoes in a creamy broth.", "price": 8.99, "category": "Soups & Salads", "ingredients": "Italian sausage, kale, russet potatoes, heavy cream, chicken broth, garlic, onion, red pepper flakes", "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80"},
        {"name": "Tiramisu", "description": "Espresso-soaked ladyfingers, layered with mascarpone cream and dusted with cocoa.", "price": 9.99, "category": "Desserts", "ingredients": "Ladyfingers, espresso, mascarpone, eggs, sugar, cocoa powder, Marsala wine", "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&q=80"},
        {"name": "Warm Italian Doughnuts (Zeppole)", "description": "Fried dough tossed in powdered sugar, served with raspberry sauce and chocolate sauce.", "price": 9.49, "category": "Desserts", "ingredients": "Flour, butter, eggs, sugar, vanilla, powdered sugar, raspberry sauce, chocolate sauce", "image_url": "https://images.unsplash.com/photo-1484723091739-30a097e8f929?w=400&q=80"},
    ],

    "seed_starbucks_nyc": [
        {"name": "Caramel Macchiato", "description": "Freshly steamed milk with vanilla-flavored syrup, espresso and caramel drizzle.", "price": 5.75, "category": "Hot Coffees", "ingredients": "Espresso, steamed milk, vanilla syrup, caramel sauce drizzle", "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400&q=80"},
        {"name": "Pumpkin Spice Latte", "description": "Espresso with steamed milk and real pumpkin, cinnamon, nutmeg and clove flavors.", "price": 6.25, "category": "Hot Coffees", "ingredients": "Espresso, steamed milk, pumpkin spice sauce (pumpkin puree, cinnamon, nutmeg, clove), whipped cream", "image_url": "https://images.unsplash.com/photo-1510626176961-4b57d4fbad03?w=400&q=80"},
        {"name": "Iced Caramel Macchiato", "description": "Milk marked with vanilla syrup and fresh espresso, finished with a caramel drizzle. Served over ice.", "price": 5.95, "category": "Cold Coffees", "ingredients": "Espresso, cold milk, vanilla syrup, ice, caramel sauce", "image_url": "https://images.unsplash.com/photo-1572442388796-11668a67e53d?w=400&q=80"},
        {"name": "Cold Brew Coffee", "description": "Slow-steeped for 20 hours for a smooth, naturally sweet flavor. Served unsweetened over ice.", "price": 4.95, "category": "Cold Coffees", "ingredients": "Cold brew coffee concentrate, water, ice", "image_url": "https://images.unsplash.com/photo-1579888944880-d98341245702?w=400&q=80"},
        {"name": "Mocha Frappuccino", "description": "Coffee, milk and mocha sauce blended with ice, topped with whipped cream.", "price": 5.75, "category": "Frappuccinos", "ingredients": "Frappuccino roast coffee, milk, ice, mocha sauce, whipped cream", "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400&q=80"},
        {"name": "Caramel Frappuccino", "description": "Buttery caramel syrup blended with coffee, milk and ice, topped with whipped cream and caramel drizzle.", "price": 5.75, "category": "Frappuccinos", "ingredients": "Frappuccino roast coffee, caramel syrup, milk, ice, whipped cream, caramel drizzle", "image_url": "https://images.unsplash.com/photo-1560512823-829485b8bf24?w=400&q=80"},
        {"name": "Mango Dragonfruit Refresher", "description": "Sweet mango flavors accented by passion fruit and a splash of coconut milk.", "price": 5.25, "category": "Refreshers", "ingredients": "Water, dragonfruit pieces, mango syrup, green coffee extract, coconut milk", "image_url": "https://images.unsplash.com/photo-1615478503562-ec2d8aa0e24e?w=400&q=80"},
        {"name": "Chocolate Croissant", "description": "Flaky, buttery croissant dough filled with rich dark chocolate. Baked fresh daily.", "price": 3.75, "category": "Bakery", "ingredients": "Enriched flour, butter, sugar, dark chocolate filling, eggs, yeast, salt", "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400&q=80"},
        {"name": "Impossible Breakfast Sandwich", "description": "Cage-free egg, aged cheddar cheese and Impossible sausage on an artisan ciabatta roll.", "price": 6.45, "category": "Bakery", "ingredients": "Impossible sausage, cage-free egg, cheddar cheese, ciabatta roll", "image_url": "https://images.unsplash.com/photo-1533089860892-a7c6f10a081a?w=400&q=80"},
        {"name": "Green Tea Latte", "description": "Smooth, sweet ceremonial matcha tea blended with steamed milk.", "price": 5.25, "category": "Hot Teas", "ingredients": "Matcha green tea powder, steamed milk, simple syrup", "image_url": "https://images.unsplash.com/photo-1515823662972-da6a2e4d3002?w=400&q=80"},
    ],
}


def seed():
    create_tables()
    db = SessionLocal()
    try:
        print("\n=== AliEATS Database Seeder ===\n")

        # 1. Insert restaurants
        created = 0
        for data in RESTAURANTS:
            existing = db.query(Restaurant).filter(
                Restaurant.google_place_id == data["google_place_id"]
            ).first()
            if existing:
                print(f"  [skip]  {data['name']} already exists (id={existing.id})")
                continue
            r = Restaurant(**data)
            db.add(r)
            db.commit()
            db.refresh(r)
            created += 1
            print(f"  [added] {r.name} (id={r.id})")

        print(f"\n  {created} new restaurants added.\n")

        # 2. Insert menus
        total_items = 0
        for place_id, items in MENUS.items():
            restaurant = db.query(Restaurant).filter(
                Restaurant.google_place_id == place_id
            ).first()
            if not restaurant:
                print(f"  [warn]  No restaurant found for place_id={place_id}")
                continue

            existing_count = db.query(MenuItem).filter(
                MenuItem.restaurant_id == restaurant.id
            ).count()
            if existing_count > 0:
                print(f"  [skip]  {restaurant.name} already has {existing_count} menu items")
                continue

            for i, item in enumerate(items):
                mi = MenuItem(
                    restaurant_id=restaurant.id,
                    name=item["name"],
                    description=item.get("description", ""),
                    price=item["price"],
                    category=item.get("category", "Other"),
                    ingredients=item.get("ingredients", ""),
                    image_url=item.get("image_url", ""),
                    is_available=True,
                    sort_order=i,
                )
                db.add(mi)
                total_items += 1

            db.commit()
            print(f"  [menu]  {restaurant.name} — {len(items)} items added")

        print(f"\n=== Done! {total_items} menu items seeded. ===\n")

    finally:
        db.close()


if __name__ == "__main__":
    seed()
