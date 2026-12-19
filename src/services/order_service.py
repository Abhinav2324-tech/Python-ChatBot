"""UC9 - Manage the cart. UC10 - Record confirmed demo orders."""

from exceptions.chatbot_exceptions import InputError
from utils.menu import MENU

MAX_QUANTITY = 20


class OrderService:
    """Manage menu selections independently of the language model."""

    def __init__(self):
        self.cart = {}
        self.order_count = 0
        self.last_receipt = None

    def change_quantity(self, action, details):
        """Add or remove food by code or exact name."""
        quantity, item_text = self._read_item(details)
        code = self._find_item(item_text)
        current = self.cart.get(code, 0)
        updated = current + quantity if action == "add" else current - quantity

        # UC9 - Reject invalid changes before modifying the cart.
        if updated < 0:
            raise InputError(f"Your cart only has {current} of {MENU[code].name}.")
        if updated > MAX_QUANTITY:
            raise InputError(f"The limit is {MAX_QUANTITY} per menu item.")
        if updated == 0:
            del self.cart[code]
        else:
            self.cart[code] = updated

        verb = "Added" if action == "add" else "Removed"
        return f"{verb} {quantity} x {MENU[code].name}."

    def summary(self):
        """Format the cart and calculate the total using menu prices."""
        if not self.cart:
            return "Your cart is empty."
        lines = []
        total = 0
        for code, quantity in self.cart.items():
            item = MENU[code]
            subtotal = item.price * quantity
            total += subtotal
            lines.append(f"{quantity} x {item.name} - INR {subtotal}")
        lines.append(f"Total: INR {total}")
        return "\n".join(lines)

    # UC10 - Capture an itemized receipt before emptying the confirmed cart.
    def place_order(self):
        """Record a confirmed order in this session and return its receipt."""
        if not self.cart:
            raise InputError("Add a menu item to your cart before checkout.")
        self.order_count += 1
        self.last_receipt = (
            f"Demo order FOOD-{self.order_count:03d} placed.\n{self.summary()}"
        )
        self.cart.clear()
        return self.last_receipt

    @staticmethod
    def _read_item(details):
        if not details:
            raise InputError("Provide a menu item, for example: add 2 burger.")
        first, *rest = details.split(maxsplit=1)
        if not first.isdecimal() and not first.startswith(("+", "-")):
            return 1, details
        if not first.isascii() or not first.isdecimal() or len(first) > 2:
            raise InputError(f"Use a whole-number quantity from 1 to {MAX_QUANTITY}.")
        quantity = int(first)
        if not 1 <= quantity <= MAX_QUANTITY:
            raise InputError(f"Use a whole-number quantity from 1 to {MAX_QUANTITY}.")
        if not rest:
            raise InputError("Provide a menu item after the quantity.")
        return quantity, rest[0]

    @staticmethod
    def _find_item(item_text):
        name = item_text.lower()
        for code, item in MENU.items():
            if name in (code, item.name.lower()):
                return code
        raise InputError("Unknown menu item. Use /menu to see item names and codes.")
