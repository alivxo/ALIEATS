"""
Real restaurant menu seed script for AliEATS.
Populates menu items for well-known chain restaurants already in the DB.
Matches by restaurant name (case-insensitive substring).

Usage:
    cd backend
    python seed_real_menus.py

Sources (prices current as of March 2026, approximate USA averages):
  McDonald's    – mcdonalds.com / secretmenus.com
  Domino's      – dominos.com / fastfoodmenuprices.com
  Chipotle      – chipotle.com / chipotlemenus.us
  Panda Express – pandaexpress.com / pandaexpresmenus.com
  Shake Shack   – shakeshack.com / shakeshacksmenus.com
  Subway        – subway.com / subwaymenupedia.com
  Chick-fil-A   – chick-fil-a.com / chickfilmenu.com
  Panera Bread  – panerabread.com / panerabread-menus.com
  Olive Garden  – olivegarden.com / theolivegardenmenus.us
  Starbucks     – starbucks.com / allaboutstarbucks.com
"""
import sys
sys.path.insert(0, ".")

from app.database import SessionLocal, create_tables
from app.models.restaurant import Restaurant
from app.models.menu_item import MenuItem

# ---------------------------------------------------------------------------
# Menu data keyed by brand name (matched via case-insensitive substring).
# Each item has: name, description, price, category, ingredients, image_url
# Unsplash photos chosen to match each item as closely as possible.
# ---------------------------------------------------------------------------

BRAND_MENUS = {

    # -----------------------------------------------------------------------
    # McDONALD'S
    # -----------------------------------------------------------------------
    "mcdonald": [
        {
            "name": "Big Mac",
            "description": "Two 100% beef patties, special sauce, lettuce, American cheese, pickles, and onions on a sesame seed bun.",
            "price": 5.29,
            "category": "Burgers",
            "ingredients": "Beef patties (x2), sesame seed bun, Big Mac sauce, American cheese (x2), shredded lettuce, pickles, onion",
            "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80",
        },
        {
            "name": "Quarter Pounder with Cheese",
            "description": "A quarter-pound of 100% fresh beef cooked when ordered, topped with two slices of melty American cheese, slivered onions, tangy pickles, ketchup, and mustard.",
            "price": 5.79,
            "category": "Burgers",
            "ingredients": "Fresh beef quarter-pound patty, sesame seed bun, American cheese (x2), onion, pickles, ketchup, mustard",
            "image_url": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=400&q=80",
        },
        {
            "name": "McCrispy Chicken Sandwich",
            "description": "A crispy, juicy chicken fillet served on a toasted potato roll with crinkle-cut pickles and butter.",
            "price": 4.99,
            "category": "Chicken",
            "ingredients": "Crispy chicken breast fillet, potato roll, crinkle-cut pickles, butter",
            "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80",
        },
        {
            "name": "10-Piece Chicken McNuggets",
            "description": "Tender and crispy chicken McNuggets made with 100% white meat chicken.",
            "price": 5.49,
            "category": "Chicken",
            "ingredients": "White chicken breast meat, water, salt, natural flavor, battered and breaded with enriched flour",
            "image_url": "https://images.unsplash.com/photo-1562967914-608f82629710?w=400&q=80",
        },
        {
            "name": "World Famous Fries (Medium)",
            "description": "McDonald's iconic golden, crispy French fries — lightly salted and always delicious.",
            "price": 3.29,
            "category": "Sides",
            "ingredients": "Potatoes, vegetable oil (canola, corn, soybean, hydrogenated soybean), dextrose, sodium acid pyrophosphate, salt",
            "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80",
        },
        {
            "name": "Egg McMuffin",
            "description": "A freshly cracked Grade A egg, Canadian-style bacon, and American cheese on a toasted English muffin.",
            "price": 3.99,
            "category": "Breakfast",
            "ingredients": "Egg, Canadian bacon, American cheese, English muffin, butter",
            "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80",
        },
        {
            "name": "McFlurry with Oreo Cookies",
            "description": "Creamy vanilla soft serve swirled with crunchy OREO cookie pieces.",
            "price": 3.49,
            "category": "Desserts & Shakes",
            "ingredients": "Vanilla reduced fat ice cream, Oreo cookie pieces (enriched flour, sugar, palm oil, cocoa)",
            "image_url": "https://images.unsplash.com/photo-1497034825429-c343d7c6a68f?w=400&q=80",
        },
        {
            "name": "Fountain Drink (Large)",
            "description": "Your choice of soft drink — Coca-Cola, Sprite, Dr Pepper, Fanta Orange, and more.",
            "price": 1.99,
            "category": "Drinks",
            "ingredients": "Carbonated water, high fructose corn syrup, caramel color, phosphoric acid, natural flavors, caffeine",
            "image_url": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=400&q=80",
        },
        {
            "name": "Snack Wrap",
            "description": "A McCrispy chicken strip with shredded cheese, lettuce, and creamy ranch or spicy pepper sauce in a warm flour tortilla.",
            "price": 2.99,
            "category": "Chicken",
            "ingredients": "McCrispy chicken strip, flour tortilla, American cheese, shredded lettuce, ranch or spicy pepper sauce",
            "image_url": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=400&q=80",
        },
        {
            "name": "Apple Pie",
            "description": "Warm, flaky pastry filled with sweet cinnamon-spiced apples.",
            "price": 1.99,
            "category": "Desserts & Shakes",
            "ingredients": "Enriched flour, apples, sugar, cinnamon, butter, water, salt",
            "image_url": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # DOMINO'S PIZZA
    # -----------------------------------------------------------------------
    "domino": [
        {
            "name": "Pepperoni Pizza (Large, Hand Tossed)",
            "description": "Hand-tossed crust loaded with robust tomato sauce, a generous layer of mozzarella cheese, and classic pepperoni.",
            "price": 14.99,
            "category": "Pizza",
            "ingredients": "Pizza dough, robust tomato sauce, mozzarella cheese, pepperoni",
            "image_url": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=400&q=80",
        },
        {
            "name": "ExtravaganZZa Feast (Large)",
            "description": "Pepperoni, ham, Italian sausage, beef, onions, green peppers, mushrooms, and black olives on a mozzarella base.",
            "price": 17.99,
            "category": "Pizza",
            "ingredients": "Pizza dough, tomato sauce, mozzarella, pepperoni, ham, Italian sausage, beef, onions, green peppers, mushrooms, black olives",
            "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80",
        },
        {
            "name": "Wisconsin 6 Cheese Pizza (Medium)",
            "description": "Feta, provolone, cheddar, Parmesan-Asiago, and mozzarella cheeses on a garlic Parmesan sauce, sprinkled with oregano.",
            "price": 13.99,
            "category": "Pizza",
            "ingredients": "Pizza dough, garlic Parmesan sauce, mozzarella, provolone, cheddar, feta, Parmesan-Asiago, oregano",
            "image_url": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&q=80",
        },
        {
            "name": "Stuffed Cheesy Bread",
            "description": "Oven-baked breadsticks stuffed and smothered in a blend of mozzarella and cheddar cheeses, with garlic and herbs.",
            "price": 7.99,
            "category": "Sides",
            "ingredients": "Bread dough, mozzarella cheese, cheddar cheese, garlic, butter, Italian seasoning",
            "image_url": "https://images.unsplash.com/photo-1619096252214-ef06c45683e3?w=400&q=80",
        },
        {
            "name": "Boneless Chicken Wings (8-Piece)",
            "description": "Breaded boneless chicken pieces tossed in your choice of sauce — Hot Buffalo, Sweet Mango Habanero, Honey BBQ, or more.",
            "price": 9.99,
            "category": "Chicken & Sides",
            "ingredients": "Chicken breast, breading, choice of sauce (Buffalo, BBQ, Honey, or Plain)",
            "image_url": "https://images.unsplash.com/photo-1567620832903-9fc6debc209f?w=400&q=80",
        },
        {
            "name": "Parmesan Bread Bites (16-Piece)",
            "description": "Handmade from fresh, buttery pan dough, baked and drizzled with garlic, then sprinkled with Parmesan cheese.",
            "price": 6.19,
            "category": "Sides",
            "ingredients": "Pan pizza dough, butter, garlic, Parmesan cheese, Italian seasoning",
            "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400&q=80",
        },
        {
            "name": "Chicken Alfredo Pasta",
            "description": "Penne pasta with grilled chicken breast and rich, creamy Alfredo sauce, baked to perfection in an oven-safe dish.",
            "price": 10.99,
            "category": "Pasta",
            "ingredients": "Penne pasta, grilled chicken, Alfredo cream sauce (cream, Parmesan, garlic, butter), Italian seasoning",
            "image_url": "https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=400&q=80",
        },
        {
            "name": "Chocolate Lava Crunch Cakes (2-Pack)",
            "description": "Oven-baked chocolate cake with a warm, gooey chocolate fudge center, dusted with powdered sugar.",
            "price": 6.99,
            "category": "Desserts",
            "ingredients": "Dark chocolate, butter, eggs, flour, sugar, cocoa powder, powdered sugar",
            "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80",
        },
        {
            "name": "Garden Fresh Salad",
            "description": "Fresh baby spinach, onions, mushrooms, tomatoes, black olives, feta, provolone, and mozzarella with garlic herb seasoning.",
            "price": 7.99,
            "category": "Salads",
            "ingredients": "Baby spinach, mushrooms, tomatoes, black olives, onions, feta, provolone, mozzarella, garlic herb seasoning",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Marinara Dipping Sauce",
            "description": "Tangy, zesty marinara sauce — perfect for dipping breadsticks or crust.",
            "price": 0.99,
            "category": "Dipping Cups",
            "ingredients": "Tomatoes, garlic, olive oil, basil, oregano, salt",
            "image_url": "https://images.unsplash.com/photo-1589985270826-4b7bb135bc9d?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # CHIPOTLE MEXICAN GRILL
    # -----------------------------------------------------------------------
    "chipotle": [
        {
            "name": "Chicken Burrito",
            "description": "A warm flour tortilla stuffed with adobo-marinated grilled chicken, cilantro-lime rice, black beans, fresh tomato salsa, and sour cream.",
            "price": 10.40,
            "category": "Burritos",
            "ingredients": "Flour tortilla, adobo-marinated chicken, cilantro-lime white rice, black beans, fresh tomato salsa, sour cream, shredded Monterey Jack cheese",
            "image_url": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=400&q=80",
        },
        {
            "name": "Steak Burrito Bowl",
            "description": "Grilled steak over cilantro-lime rice with pinto beans, roasted chili-corn salsa, cheese, and guacamole.",
            "price": 12.45,
            "category": "Burrito Bowls",
            "ingredients": "Grilled steak, cilantro-lime white rice, pinto beans, roasted chili-corn salsa, shredded cheese, guacamole",
            "image_url": "https://images.unsplash.com/photo-1543826173-1beeb97525d8?w=400&q=80",
        },
        {
            "name": "Chicken Burrito Bowl",
            "description": "Adobo-marinated grilled chicken served over cilantro-lime brown rice with black beans, fresh tomato salsa, and cheese.",
            "price": 9.25,
            "category": "Burrito Bowls",
            "ingredients": "Adobo-marinated chicken, cilantro-lime brown rice, black beans, fresh tomato salsa, shredded cheese, lettuce",
            "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&q=80",
        },
        {
            "name": "Carnitas Tacos (3 Tacos)",
            "description": "Three soft corn tortillas filled with slow-braised pork carnitas, tomatillo-red chili salsa, cheese, and sour cream.",
            "price": 11.25,
            "category": "Tacos",
            "ingredients": "Corn tortillas (x3), slow-braised pork carnitas, tomatillo-red chili salsa, shredded cheese, sour cream, fresh cilantro",
            "image_url": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b?w=400&q=80",
        },
        {
            "name": "Barbacoa Quesadilla",
            "description": "A four-cheese blend with slow-braised barbacoa beef in a toasted flour tortilla, served with salsa and sour cream.",
            "price": 12.95,
            "category": "Quesadillas",
            "ingredients": "Flour tortilla, barbacoa beef, Monterey Jack cheese, tomatillo salsa, sour cream",
            "image_url": "https://images.unsplash.com/photo-1618040996337-56904b7850b9?w=400&q=80",
        },
        {
            "name": "Sofritas Bowl (Vegan)",
            "description": "Organic braised tofu with poblano peppers, chipotle chili, and roasted spices over brown rice with black beans and guacamole.",
            "price": 9.25,
            "category": "Burrito Bowls",
            "ingredients": "Braised organic tofu (poblano, roasted spices, chipotle), cilantro-lime brown rice, black beans, guacamole, fresh tomato salsa",
            "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&q=80",
        },
        {
            "name": "Chips & Guacamole",
            "description": "House-made tortilla chips seasoned with lime and kosher salt, served with freshly prepared guacamole.",
            "price": 5.20,
            "category": "Sides",
            "ingredients": "Corn tortilla chips, lime, kosher salt, avocado, fresh lime juice, cilantro, red onion, jalapeño, salt",
            "image_url": "https://images.unsplash.com/photo-1551818255-e6e10975bc17?w=400&q=80",
        },
        {
            "name": "Chips & Queso Blanco",
            "description": "Crispy tortilla chips paired with Chipotle's creamy, smooth white cheese dip with a hint of poblano and serrano peppers.",
            "price": 4.85,
            "category": "Sides",
            "ingredients": "Corn tortilla chips, white cheese (Monterey Jack), poblano peppers, serrano peppers, onion, garlic, lime juice",
            "image_url": "https://images.unsplash.com/photo-1564671165093-20688ff1fffa?w=400&q=80",
        },
        {
            "name": "Organic Lemonade (Large)",
            "description": "Freshly made organic lemonade — bright, tart, and refreshingly sweet.",
            "price": 3.75,
            "category": "Drinks",
            "ingredients": "Organic lemon juice, organic cane sugar, water",
            "image_url": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # PANDA EXPRESS
    # -----------------------------------------------------------------------
    "panda express": [
        {
            "name": "Plate (2 Entrees + 1 Side)",
            "description": "Choose any two entrees and one side. The classic way to experience Panda Express.",
            "price": 10.30,
            "category": "Meals",
            "ingredients": "Choice of two entrees (see below) + choice of side (Chow Mein, Fried Rice, Steamed White Rice, or Super Greens)",
            "image_url": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=400&q=80",
        },
        {
            "name": "Original Orange Chicken",
            "description": "Crispy, juicy chunks of all-white-meat chicken in a tangy, sweet orange sauce — Panda's #1 bestseller.",
            "price": 6.50,
            "category": "Entrees",
            "ingredients": "Chicken breast, orange sauce (orange zest, soy sauce, ginger, garlic, chili, sugar, vinegar), cornstarch, vegetable oil",
            "image_url": "https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=400&q=80",
        },
        {
            "name": "Beijing Beef",
            "description": "Crispy beef and bell peppers tossed in a sweet and spicy sauce. Bold, saucy, and satisfying.",
            "price": 6.50,
            "category": "Entrees",
            "ingredients": "Beef, bell peppers, onion, Beijing sauce (soy sauce, vinegar, sugar, chili, garlic), cornstarch",
            "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80",
        },
        {
            "name": "Broccoli Beef",
            "description": "Tender beef with fresh broccoli florets in a savory ginger soy sauce. A lighter, well-loved classic.",
            "price": 6.50,
            "category": "Entrees",
            "ingredients": "Beef, broccoli, soy sauce, ginger, garlic, sesame oil, cornstarch",
            "image_url": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&q=80",
        },
        {
            "name": "Kung Pao Chicken",
            "description": "Diced chicken, peanuts, vegetables, and chili peppers in a bold, spicy Kung Pao sauce.",
            "price": 6.50,
            "category": "Entrees",
            "ingredients": "Chicken breast, peanuts, zucchini, onion, red bell pepper, dried chili peppers, Kung Pao sauce (soy sauce, vinegar, sugar, chili)",
            "image_url": "https://images.unsplash.com/photo-1567620832903-9fc6debc209f?w=400&q=80",
        },
        {
            "name": "Honey Walnut Shrimp",
            "description": "Large prawns coated in a light batter, tossed in a creamy honey sauce, and topped with glazed walnuts.",
            "price": 7.70,
            "category": "Entrees",
            "ingredients": "Shrimp, candied walnuts, honey sauce (honey, cream, condensed milk, mayo), cornstarch, vegetable oil",
            "image_url": "https://images.unsplash.com/photo-1565299507177-b0ac66763828?w=400&q=80",
        },
        {
            "name": "Chow Mein",
            "description": "Stir-fried wheat noodles with crisp cabbage, celery, and onion in a savory soy sauce blend.",
            "price": 4.40,
            "category": "Sides",
            "ingredients": "Wheat noodles, cabbage, celery, onion, soy sauce, sesame oil, garlic",
            "image_url": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=400&q=80",
        },
        {
            "name": "Fried Rice",
            "description": "Steamed rice stir-fried with eggs, peas, carrots, and green onion in a light soy sauce.",
            "price": 4.40,
            "category": "Sides",
            "ingredients": "White rice, eggs, peas, carrots, green onion, soy sauce, sesame oil",
            "image_url": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=400&q=80",
        },
        {
            "name": "Super Greens",
            "description": "A healthy blend of broccoli, kale, and cabbage, lightly steamed.",
            "price": 4.40,
            "category": "Sides",
            "ingredients": "Broccoli, kale, cabbage",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Apple Pie Roll",
            "description": "A crispy, flaky roll filled with sweet cinnamon-spiced apple filling — a fan-favorite dessert.",
            "price": 2.00,
            "category": "Desserts",
            "ingredients": "Egg roll wrapper, apples, cinnamon, sugar, butter",
            "image_url": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # SHAKE SHACK
    # -----------------------------------------------------------------------
    "shake shack": [
        {
            "name": "ShackBurger",
            "description": "Cheeseburger topped with lettuce, tomato, and ShackSauce on a non-GMO potato bun. Made with 100% Angus beef, no hormones added.",
            "price": 7.99,
            "category": "Burgers",
            "ingredients": "100% Angus beef patty, American cheese, potato bun, green leaf lettuce, plum tomato, ShackSauce (mayo, dijon, ketchup, relish, hot sauce)",
            "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80",
        },
        {
            "name": "SmokeShack",
            "description": "Cheeseburger with all-natural applewood smoked bacon and chopped cherry peppers.",
            "price": 10.49,
            "category": "Burgers",
            "ingredients": "100% Angus beef patty, American cheese, potato bun, applewood smoked bacon, chopped cherry peppers, ShackSauce",
            "image_url": "https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=400&q=80",
        },
        {
            "name": "'Shroom Burger",
            "description": "A crispy-fried portobello mushroom stuffed with melted muenster and cheddar cheese, topped with lettuce, tomato, and ShackSauce. Vegetarian.",
            "price": 10.09,
            "category": "Burgers",
            "ingredients": "Portobello mushroom, muenster cheese, cheddar cheese, potato bun, green leaf lettuce, plum tomato, ShackSauce",
            "image_url": "https://images.unsplash.com/photo-1520072959219-c595dc870360?w=400&q=80",
        },
        {
            "name": "Chicken Shack",
            "description": "Crispy all-natural cage-free chicken breast with lettuce, pickles, and buttermilk herb mayo.",
            "price": 9.69,
            "category": "Chicken",
            "ingredients": "Cage-free chicken breast (buttermilk-marinated, hand-breaded), potato roll, green leaf lettuce, pickles, buttermilk herb mayo",
            "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80",
        },
        {
            "name": "Crinkle-Cut Fries",
            "description": "Golden, crispy crinkle-cut fries — lightly salted and made for dipping.",
            "price": 4.29,
            "category": "Sides",
            "ingredients": "Potatoes, vegetable oil, salt",
            "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80",
        },
        {
            "name": "Cheese Fries",
            "description": "Crinkle-cut fries smothered in Shack's signature creamy cheese sauce.",
            "price": 5.99,
            "category": "Sides",
            "ingredients": "Crinkle-cut fries, Shack cheese sauce (cheddar, cream, butter, mustard)",
            "image_url": "https://images.unsplash.com/photo-1529059997568-3d847b1154f0?w=400&q=80",
        },
        {
            "name": "Vanilla Shake",
            "description": "Hand-spun with rich, dense frozen custard made with cage-free eggs, real vanilla, and rBGH-free dairy.",
            "price": 6.49,
            "category": "Shakes & Custard",
            "ingredients": "Frozen vanilla custard (cage-free eggs, sugar, milk, cream, vanilla extract), milk",
            "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80",
        },
        {
            "name": "Chocolate Shake",
            "description": "A rich, creamy chocolate shake hand-spun with real cocoa-infused frozen custard.",
            "price": 6.49,
            "category": "Shakes & Custard",
            "ingredients": "Frozen chocolate custard (cage-free eggs, sugar, milk, cream, cocoa), milk",
            "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80",
        },
        {
            "name": "Flat-Top Hot Dog",
            "description": "A split and seared all-beef frankfurter on a toasted potato dog bun with condiments on the side.",
            "price": 5.29,
            "category": "Hot Dogs",
            "ingredients": "All-beef hot dog, potato dog bun, optional: ketchup, mustard, relish, sauerkraut",
            "image_url": "https://images.unsplash.com/photo-1612392062631-94099e374a9c?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # SUBWAY
    # -----------------------------------------------------------------------
    "subway": [
        {
            "name": "Italian B.M.T. (Footlong)",
            "description": "Genoa salami, spicy pepperoni, and Black Forest ham layered with your choice of fresh veggies, cheese, and sauces on freshly baked bread.",
            "price": 9.99,
            "category": "Subs",
            "ingredients": "Genoa salami, spicy pepperoni, Black Forest ham, choice of bread, lettuce, tomato, onion, green pepper, cucumber, pickles, provolone cheese",
            "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80",
        },
        {
            "name": "Steak & Cheese (Footlong)",
            "description": "Tender, thinly-sliced steak with melted American cheese, toasted, and topped with fresh vegetables and your favorite sauce.",
            "price": 10.99,
            "category": "Subs",
            "ingredients": "Thin-sliced ribeye steak, American cheese, toasted choice of bread, lettuce, tomato, onion, green pepper, mayo",
            "image_url": "https://images.unsplash.com/photo-1528736235302-52922df5c122?w=400&q=80",
        },
        {
            "name": "Meatball Marinara (Footlong)",
            "description": "Hearty meatballs smothered in marinara sauce, topped with provolone cheese and toasted until bubbly.",
            "price": 8.99,
            "category": "Subs",
            "ingredients": "Meatballs (beef, pork, breadcrumbs), marinara sauce, provolone cheese, toasted Italian bread, optional veggies",
            "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400&q=80",
        },
        {
            "name": "Chicken Teriyaki (Footlong)",
            "description": "Tender grilled chicken strips glazed with teriyaki sauce, served with fresh vegetables on your choice of bread.",
            "price": 9.99,
            "category": "Subs",
            "ingredients": "Teriyaki-glazed chicken strips, choice of bread, lettuce, tomato, cucumber, green pepper, onion",
            "image_url": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=400&q=80",
        },
        {
            "name": "Turkey Breast (6-Inch)",
            "description": "Sliced oven-roasted turkey breast with crisp lettuce, ripe tomatoes, and your choice of toppings on freshly baked bread.",
            "price": 6.99,
            "category": "Subs",
            "ingredients": "Oven-roasted turkey breast, choice of bread, lettuce, tomato, onion, pickles, green pepper, mayo",
            "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80",
        },
        {
            "name": "Spicy Italian (Footlong)",
            "description": "A bold combination of spicy pepperoni and Genoa salami topped with jalapeños, banana peppers, and hot sauce.",
            "price": 9.49,
            "category": "Subs",
            "ingredients": "Spicy pepperoni, Genoa salami, choice of bread, jalapeños, banana peppers, pepper jack cheese, hot sauce, lettuce, tomato",
            "image_url": "https://images.unsplash.com/photo-1528736235302-52922df5c122?w=400&q=80",
        },
        {
            "name": "Veggie Delite (Footlong)",
            "description": "A colorful medley of fresh vegetables — crisp, light, and completely customizable.",
            "price": 7.99,
            "category": "Subs",
            "ingredients": "Choice of bread, lettuce, tomato, cucumber, green pepper, red onion, black olives, banana peppers, spinach",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Chocolate Chip Cookie",
            "description": "Soft-baked cookie loaded with rich, gooey chocolate chips.",
            "price": 1.49,
            "category": "Desserts",
            "ingredients": "Enriched flour, chocolate chips, sugar, butter, egg, vanilla extract, baking soda, salt",
            "image_url": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=400&q=80",
        },
        {
            "name": "Fountain Drink (Medium)",
            "description": "Refreshing fountain drink — Coca-Cola, Diet Coke, Sprite, Lemonade, and more.",
            "price": 1.99,
            "category": "Drinks",
            "ingredients": "Carbonated water, high fructose corn syrup, caramel color, natural flavors",
            "image_url": "https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # CHICK-FIL-A
    # -----------------------------------------------------------------------
    "chick-fil-a": [
        {
            "name": "Chick-fil-A Chicken Sandwich",
            "description": "A juicy, freshly breaded chicken breast — pressure-cooked in peanut oil — with two dill pickle chips on a toasted, buttered bun. The original.",
            "price": 5.69,
            "category": "Sandwiches",
            "ingredients": "Boneless whole chicken breast, seasoned flour breading, 100% refined peanut oil, toasted buttered bun, dill pickle chips",
            "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80",
        },
        {
            "name": "Spicy Chicken Sandwich",
            "description": "A spicy, hand-breaded chicken breast with a bold cayenne and chili pepper spice blend, dill pickles, on a toasted bun.",
            "price": 5.99,
            "category": "Sandwiches",
            "ingredients": "Spicy-seasoned chicken breast, peanut oil, toasted buttered bun, dill pickle chips, cayenne pepper, chili pepper",
            "image_url": "https://images.unsplash.com/photo-1606755962773-d324e0a13086?w=400&q=80",
        },
        {
            "name": "Chick-fil-A Deluxe Sandwich",
            "description": "The classic chicken sandwich elevated with lettuce, tomato, and American cheese.",
            "price": 6.49,
            "category": "Sandwiches",
            "ingredients": "Boneless whole chicken breast, peanut oil, toasted buttered bun, dill pickles, green leaf lettuce, tomato, American cheese",
            "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=400&q=80",
        },
        {
            "name": "8-Count Chick-fil-A Nuggets",
            "description": "Bite-sized pieces of whole, boneless chicken breast, freshly breaded and pressure-cooked in peanut oil.",
            "price": 5.39,
            "category": "Nuggets & Strips",
            "ingredients": "Whole chicken breast, seasoned breading, 100% refined peanut oil",
            "image_url": "https://images.unsplash.com/photo-1562967914-608f82629710?w=400&q=80",
        },
        {
            "name": "Waffle Potato Fries (Medium)",
            "description": "Crispy, golden waffle-cut fries seasoned with sea salt — a Chick-fil-A staple.",
            "price": 2.89,
            "category": "Sides",
            "ingredients": "Potatoes, canola oil, sea salt",
            "image_url": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=400&q=80",
        },
        {
            "name": "Mac & Cheese",
            "description": "Creamy mac and cheese made with a special blend of cheeses — available as a side or a large dish.",
            "price": 3.59,
            "category": "Sides",
            "ingredients": "Elbow macaroni, cheddar cheese, parmesan, romano, Swiss cheese, cream, butter, flour, salt",
            "image_url": "https://images.unsplash.com/photo-1589367920969-ab8e050bbb04?w=400&q=80",
        },
        {
            "name": "Cobb Salad with Grilled Chicken",
            "description": "Fresh mixed greens with grilled chicken, bacon, cheddar, hard-boiled egg, grape tomatoes, roasted corn, and avocado lime ranch dressing.",
            "price": 11.09,
            "category": "Salads",
            "ingredients": "Mixed greens, grilled chicken, bacon, cheddar cheese, hard-boiled egg, grape tomatoes, roasted corn, avocado lime ranch dressing",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Chick-fil-A Milkshake (Vanilla, Large)",
            "description": "Hand-spun milkshake made with Icedream vanilla soft serve and 2% milk.",
            "price": 5.75,
            "category": "Desserts & Shakes",
            "ingredients": "Icedream (nonfat milk, sugar, cream, vanilla extract), 2% milk, whipped cream",
            "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80",
        },
        {
            "name": "Frosted Lemonade",
            "description": "Chick-fil-A's signature freshly squeezed lemonade blended with Icedream for a unique, creamy treat.",
            "price": 4.45,
            "category": "Drinks",
            "ingredients": "Freshly squeezed lemonade (lemon juice, sugar, water), Icedream vanilla soft serve",
            "image_url": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # PANERA BREAD
    # -----------------------------------------------------------------------
    "panera": [
        {
            "name": "Broccoli Cheddar Soup (Bowl)",
            "description": "Rich, creamy soup made with fresh broccoli florets, shredded carrots, and a blend of cheddar cheese. A Panera classic.",
            "price": 6.79,
            "category": "Soups",
            "ingredients": "Broccoli, shredded cheddar cheese, carrots, onion, cream, butter, flour, chicken broth, salt, pepper",
            "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80",
        },
        {
            "name": "Chipotle Chicken Avocado Melt",
            "description": "Smoked, pulled chicken with creamy avocado, smoky chipotle sauce, and smoked Gouda cheese on Black Pepper Focaccia, toasted.",
            "price": 12.19,
            "category": "Sandwiches",
            "ingredients": "Smoked pulled chicken, avocado, chipotle sauce, smoked Gouda cheese, Black Pepper Focaccia bread",
            "image_url": "https://images.unsplash.com/photo-1528736235302-52922df5c122?w=400&q=80",
        },
        {
            "name": "Fuji Apple Salad with Chicken",
            "description": "Fresh greens, arugula, and baby kale with sliced Fuji apples, gorgonzola, candied pecans, and white balsamic apple vinaigrette.",
            "price": 12.49,
            "category": "Salads",
            "ingredients": "Mixed greens, arugula, baby kale, sliced Fuji apples, gorgonzola, candied pecans, grilled chicken, white balsamic apple vinaigrette",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Mac & Cheese (Bowl)",
            "description": "Creamy, shell macaroni in a rich Vermont white cheddar sauce. Panera's fan-favorite comfort food.",
            "price": 8.99,
            "category": "Soups & Mac",
            "ingredients": "Shell pasta, Vermont white cheddar cheese, cream, butter, flour, salt, white pepper",
            "image_url": "https://images.unsplash.com/photo-1589367920969-ab8e050bbb04?w=400&q=80",
        },
        {
            "name": "Toasted Frontega Chicken Panini",
            "description": "Chipotle-seasoned chicken, fresh mozzarella, roasted tomatoes, and basil pesto on Tomato-Herb Focaccia, toasted.",
            "price": 12.29,
            "category": "Sandwiches",
            "ingredients": "Chipotle chicken, fresh mozzarella, roasted tomatoes, basil pesto, Tomato-Herb Focaccia",
            "image_url": "https://images.unsplash.com/photo-1509722747041-616f39b57569?w=400&q=80",
        },
        {
            "name": "Cinnamon Crunch Bagel",
            "description": "A freshly baked bagel with a sweet, crunchy cinnamon sugar topping — great with or without cream cheese.",
            "price": 2.19,
            "category": "Bakery",
            "ingredients": "Enriched wheat flour, cinnamon sugar topping (sugar, cinnamon, butter), yeast, salt, water",
            "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400&q=80",
        },
        {
            "name": "Kitchen Sink Cookie",
            "description": "A massive cookie loaded with semisweet chocolate chips, walnuts, and a sprinkle of sea salt.",
            "price": 2.89,
            "category": "Bakery",
            "ingredients": "Enriched flour, butter, sugar, brown sugar, eggs, semisweet chocolate chips, walnuts, vanilla, sea salt, baking soda",
            "image_url": "https://images.unsplash.com/photo-1499636136210-6f4ee915583e?w=400&q=80",
        },
        {
            "name": "Chicken Noodle Soup (Bowl)",
            "description": "Classic chicken noodle soup with tender chicken, egg noodles, and diced carrots and celery in a savory broth.",
            "price": 6.79,
            "category": "Soups",
            "ingredients": "Chicken, egg noodles, carrots, celery, onion, chicken broth, parsley, salt, pepper",
            "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80",
        },
        {
            "name": "Charged Lemonade (Mango Yuzu Citrus)",
            "description": "A refreshing, caffeinated lemonade made with real fruit juice — mango, yuzu, and citrus with a boost of plant-based caffeine.",
            "price": 4.29,
            "category": "Drinks",
            "ingredients": "Lemon juice, mango puree, yuzu juice, citrus juice, sugar, water, plant-based caffeine (green coffee extract)",
            "image_url": "https://images.unsplash.com/photo-1621263764928-df1444c5e859?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # OLIVE GARDEN
    # -----------------------------------------------------------------------
    "olive garden": [
        {
            "name": "Chicken Alfredo",
            "description": "Grilled chicken breast served over fettuccine tossed in Olive Garden's signature from-scratch Alfredo sauce.",
            "price": 20.99,
            "category": "Pasta",
            "ingredients": "Fettuccine pasta, grilled chicken breast, Alfredo sauce (cream, Parmesan, butter, garlic), parsley",
            "image_url": "https://images.unsplash.com/photo-1621996346565-e3dbc353d2e5?w=400&q=80",
        },
        {
            "name": "Five Cheese Ziti al Forno",
            "description": "Baked ziti smothered in creamy Alfredo and hearty marinara sauces with a five-cheese blend: mozzarella, provolone, Romano, Parmesan, and ricotta.",
            "price": 17.99,
            "category": "Pasta",
            "ingredients": "Ziti pasta, mozzarella, provolone, Romano, Parmesan, ricotta, Alfredo sauce, marinara sauce, Italian breadcrumbs",
            "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80",
        },
        {
            "name": "Tour of Italy",
            "description": "Taste three Italian classics in one plate: Chicken Parmigiana, Lasagna Classico, and Fettuccine Alfredo.",
            "price": 23.99,
            "category": "Classics",
            "ingredients": "Chicken breast (breaded), marinara, mozzarella, lasagna (beef, ricotta, bechamel, pasta), fettuccine, Alfredo sauce",
            "image_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&q=80",
        },
        {
            "name": "Lasagna Classico",
            "description": "Layers of pasta, homemade meat sauce with Italian sausage and ground beef, and a blend of Italian cheeses.",
            "price": 18.99,
            "category": "Classics",
            "ingredients": "Lasagna pasta, ground beef, Italian sausage, ricotta, mozzarella, Parmesan, marinara sauce, bechamel sauce, fresh basil",
            "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&q=80",
        },
        {
            "name": "Shrimp Scampi",
            "description": "Sautéed shrimp with fresh tomatoes and asparagus in a garlic butter and white wine sauce, served over angel hair pasta.",
            "price": 21.99,
            "category": "Seafood",
            "ingredients": "Shrimp, angel hair pasta, grape tomatoes, asparagus, garlic, butter, white wine, lemon juice, parsley",
            "image_url": "https://images.unsplash.com/photo-1565299507177-b0ac66763828?w=400&q=80",
        },
        {
            "name": "Soup, Salad & Breadsticks",
            "description": "Endless refills of your choice of soup (Zuppa Toscana, Chicken Gnocchi, Minestrone, or Pasta e Fagioli), signature house salad, and warm, garlic-buttered breadsticks.",
            "price": 10.99,
            "category": "Soups, Salads & Sides",
            "ingredients": "Choice of soup, romaine lettuce, olives, pepperoncini, croutons, Italian dressing, breadsticks (flour, butter, garlic, salt)",
            "image_url": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=400&q=80",
        },
        {
            "name": "Zuppa Toscana",
            "description": "Spicy Italian sausage, russet potatoes, kale, and cream in a savory chicken broth. Olive Garden's most beloved soup.",
            "price": 7.99,
            "category": "Soups, Salads & Sides",
            "ingredients": "Spicy Italian sausage, russet potatoes, kale, chicken broth, cream, garlic, onion, crushed red pepper",
            "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80",
        },
        {
            "name": "Tiramisu",
            "description": "Layers of mascarpone and espresso-soaked ladyfinger cookies dusted with rich cocoa powder.",
            "price": 9.99,
            "category": "Desserts",
            "ingredients": "Mascarpone cheese, espresso, ladyfinger cookies, eggs, sugar, heavy cream, dark rum, cocoa powder",
            "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&q=80",
        },
        {
            "name": "Herb-Grilled Salmon",
            "description": "Fresh Atlantic salmon fillet grilled with Italian herbs and olive oil, served with parmesan-garlic broccoli and lemon.",
            "price": 23.99,
            "category": "Seafood",
            "ingredients": "Atlantic salmon, Italian herbs (basil, oregano, thyme), olive oil, lemon, garlic, broccoli, Parmesan",
            "image_url": "https://images.unsplash.com/photo-1467003909585-2f8a72700288?w=400&q=80",
        },
    ],

    # -----------------------------------------------------------------------
    # STARBUCKS
    # -----------------------------------------------------------------------
    "starbucks": [
        {
            "name": "Caramel Macchiato (Grande, Iced)",
            "description": "Espresso combined with vanilla-flavored syrup, freshly steamed milk, and a bold caramel drizzle over ice.",
            "price": 6.45,
            "category": "Cold Coffees",
            "ingredients": "Espresso shots, 2% milk, vanilla syrup, ice, caramel drizzle",
            "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400&q=80",
        },
        {
            "name": "Vanilla Sweet Cream Cold Brew",
            "description": "Starbucks cold brew coffee sweetened with vanilla syrup and topped with a silky vanilla sweet cream foam.",
            "price": 5.95,
            "category": "Cold Coffees",
            "ingredients": "Cold brew coffee, vanilla syrup, vanilla sweet cream (heavy cream, 2% milk, vanilla syrup), ice",
            "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400&q=80",
        },
        {
            "name": "Caramel Frappuccino (Grande)",
            "description": "Coffee, milk, and ice blended with rich caramel sauce, topped with whipped cream and a caramel drizzle.",
            "price": 6.25,
            "category": "Frappuccinos",
            "ingredients": "Ice, 2% milk, Frappuccino Roast coffee, caramel syrup, whipped cream, caramel drizzle, Frappuccino Syrup",
            "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80",
        },
        {
            "name": "Mocha Frappuccino (Grande)",
            "description": "Coffee, milk, mocha sauce, and ice blended into a creamy, chocolatey beverage topped with whipped cream.",
            "price": 6.25,
            "category": "Frappuccinos",
            "ingredients": "Ice, 2% milk, Frappuccino Roast coffee, mocha sauce, whipped cream, Frappuccino Syrup",
            "image_url": "https://images.unsplash.com/photo-1572490122747-3968b75cc699?w=400&q=80",
        },
        {
            "name": "Pumpkin Spice Latte (Grande)",
            "description": "The iconic fall drink: espresso with pumpkin and warming spices, steamed milk, and whipped cream with pumpkin pie spice. Available seasonally.",
            "price": 5.95,
            "category": "Hot Coffees",
            "ingredients": "Espresso shots, 2% milk, pumpkin spice sauce (pumpkin puree, cinnamon, ginger, clove, nutmeg), whipped cream, pumpkin pie spice",
            "image_url": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=400&q=80",
        },
        {
            "name": "Nitro Cold Brew (Grande)",
            "description": "Cold brew coffee infused with nitrogen for a smooth, creamy, naturally sweet texture with a velvety cascading effect.",
            "price": 5.75,
            "category": "Cold Coffees",
            "ingredients": "Cold brew coffee, nitrogen gas",
            "image_url": "https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=400&q=80",
        },
        {
            "name": "Pink Drink (Grande)",
            "description": "A Starbucks original fan-favorite: Strawberry Acai Refresher with coconut milk instead of water, topped with a scoop of strawberries.",
            "price": 5.75,
            "category": "Refreshers",
            "ingredients": "Strawberry Acai base, coconut milk, ice, freeze-dried strawberries, green coffee extract (caffeine)",
            "image_url": "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=400&q=80",
        },
        {
            "name": "Iced Matcha Latte (Grande)",
            "description": "Finely-milled Japanese matcha green tea blended with milk over ice — earthy, smooth, and lightly sweet.",
            "price": 5.25,
            "category": "Cold Teas",
            "ingredients": "Finely ground matcha tea, 2% milk, simple syrup, ice",
            "image_url": "https://images.unsplash.com/photo-1543946207-39bd91e70ca7?w=400&q=80",
        },
        {
            "name": "Butter Croissant",
            "description": "A classic French-style croissant made with real butter — light, flaky layers baked fresh daily.",
            "price": 3.45,
            "category": "Bakery",
            "ingredients": "Enriched flour, butter, milk, eggs, yeast, sugar, salt",
            "image_url": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?w=400&q=80",
        },
        {
            "name": "Iced Lemon Loaf",
            "description": "A moist, citrusy lemon loaf with a bright, sweet icing glaze — a beloved Starbucks bakery staple.",
            "price": 3.95,
            "category": "Bakery",
            "ingredients": "Enriched flour, sugar, eggs, butter, lemon oil, lemon zest, vanilla, baking powder, salt, icing (sugar, lemon juice)",
            "image_url": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&q=80",
        },
    ],
}


# ---------------------------------------------------------------------------
# Helper: match a restaurant row to a brand key
# ---------------------------------------------------------------------------

def find_brand_key(restaurant_name: str) -> str | None:
    name_lower = restaurant_name.lower()
    for brand_key in BRAND_MENUS:
        if brand_key in name_lower:
            return brand_key
    return None


# ---------------------------------------------------------------------------
# Seed function
# ---------------------------------------------------------------------------

def seed():
    create_tables()
    db = SessionLocal()
    try:
        restaurants = db.query(Restaurant).all()
        if not restaurants:
            print(
                "No restaurants found in the database.\n"
                "Search for restaurants via the /api/v1/restaurants endpoint first,\n"
                "then re-run this script."
            )
            return

        seeded_count = 0
        skipped_count = 0
        unknown_count = 0

        for restaurant in restaurants:
            existing = db.query(MenuItem).filter(
                MenuItem.restaurant_id == restaurant.id
            ).count()

            if existing > 0:
                print(f"  [skip]    {restaurant.name} — already has {existing} item(s)")
                skipped_count += 1
                continue

            brand_key = find_brand_key(restaurant.name)
            if brand_key is None:
                print(f"  [unknown] {restaurant.name} — no brand match found")
                unknown_count += 1
                continue

            items = BRAND_MENUS[brand_key]
            for sort_idx, item_data in enumerate(items):
                item = MenuItem(
                    restaurant_id=restaurant.id,
                    is_available=True,
                    sort_order=sort_idx,
                    **item_data,
                )
                db.add(item)

            seeded_count += len(items)
            print(f"  [seeded]  {restaurant.name} ({brand_key}) — {len(items)} items added")

        db.commit()
        print(
            f"\nDone. Seeded {seeded_count} item(s) total. "
            f"Skipped {skipped_count} restaurant(s) (already had items). "
            f"Unmatched {unknown_count} restaurant(s)."
        )

    finally:
        db.close()


if __name__ == "__main__":
    seed()
