"""UC3 - Define the sample restaurant menu shared by the console and chatbot."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MenuItem:
    name: str
    price: int
    description: str


# UC3 - Item codes stay the same in the menu, conversation, and order commands.
MENU = {
    "pizza": MenuItem("Margherita Pizza", 299, "Vegetarian, with tomato, mozzarella, and basil"),
    "burger": MenuItem("Paneer Burger", 199, "Vegetarian, with a paneer patty and lettuce"),
    "wrap": MenuItem("Chicken Wrap", 229, "Grilled chicken, lettuce, and tomato"),
    "fries": MenuItem("French Fries", 99, "Vegetarian potato fries"),
    "lime": MenuItem("Lime Soda", 79, "Vegetarian sparkling lime drink"),
}


def format_menu():
    """Show the current menu with item codes and prices in rupees."""
    return "\n".join(
        f"{code} - {item.name} (INR {item.price}): {item.description}"
        for code, item in MENU.items()
    )
