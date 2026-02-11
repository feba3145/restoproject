MENU = {
    "appetizers": {
        "Garlic Bread": 8.99,
        "Caesar Salad": 12.99,
        "Buffalo Wings": 14.99,
        "Cheese Garlic Bread": 12.99,
        "Greek Salad": 11.99,
        "Veg Spring Rolls": 10.99
    },
    "main_courses_veg": {
        "Margherita Pizza": 18.99,
        "Veg Supreme Pizza": 20.99,
        "Paneer Butter Masala": 17.99,
        "Vegetable Fried Rice": 15.99,
        "Veg Pasta Alfredo": 16.99
    },
    "main_courses_nonveg": {
        "Grilled Chicken": 22.99,
        "Chicken Biryani": 19.99,
        "Butter Chicken": 21.99,
        "Beef Burger": 16.99,
        "Pasta Carbonara": 19.99
    },
    "desserts": {
        "Chocolate Cake": 9.99,
        "Ice Cream": 6.99,
        "Tiramisu": 11.99,
        "Gulab Jamun": 7.99
    },
    "beverages": {
        "Mineral Water": 1.99,
        "Coke": 3.99,
        "Wine": 8.99,
        "Fresh Lime Soda": 4.99,
        "Cold Coffee": 5.99,
        "Hot Coffee": 4.99,
        "Tea": 3.49,
        "Milkshake": 7.99
    }
}

def get_menu_text():
    menu_text = "🍽️ RESTAURANT MENU 🍽️\n\n"
    for category, items in MENU.items():
        menu_text += f"{category.replace('_', ' ').title()}:\n"
        for item, price in items.items():
            menu_text += f"  • {item}: ${price}\n"
        menu_text += "\n"
    return menu_text

def get_item_price(item_name):
    for category in MENU.values():
        for item, price in category.items():
            if item.lower() == item_name.lower():
                return price
    return None