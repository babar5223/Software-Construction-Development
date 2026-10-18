"""shopping_cart.py - A small ShoppingCart class.

Each cart keeps its own list of items and the operations that work on it.
"""


class ShoppingCart:
    """A shopping cart that stores items and calculates their total."""

    def __init__(self, owner):
        self.owner = owner      # name of the person who owns the cart
        self.items = []         # each cart gets its OWN list

    def add_item(self, name, price, quantity=1):
        """Add a product with its price and quantity to the cart."""
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity <= 0:
            raise ValueError("Quantity must be at least 1.")

        item = {"name": name, "price": price, "quantity": quantity}
        self.items.append(item)

    def remove_item(self, name):
        """Remove every entry with this product name.

        Returns True if something was removed, otherwise False.
        """
        remaining_items = []
        for item in self.items:
            if item["name"] != name:
                remaining_items.append(item)

        was_removed = len(remaining_items) < len(self.items)
        self.items = remaining_items
        return was_removed

    def calculate_total(self):
        """Return the total cost of all items (price x quantity)."""
        total = 0
        for item in self.items:
            total += item["price"] * item["quantity"]
        return round(total, 2)

    def show_cart(self):
        """Print the cart contents and the total."""
        print(f"--- {self.owner}'s cart ---")
        if len(self.items) == 0:
            print("The cart is empty.")
        for item in self.items:
            line_total = item["price"] * item["quantity"]
            print(f"{item['name']}: {item['quantity']} x {item['price']:.2f} = {line_total:.2f}")
        print(f"Total: {self.calculate_total():.2f}")


def main():
    # Two carts with different items
    cart_one = ShoppingCart("Ali")
    cart_one.add_item("Laptop", 1200.00, 1)
    cart_one.add_item("Mouse", 25.50, 2)

    cart_two = ShoppingCart("Sara")
    cart_two.add_item("Notebook", 3.75, 4)
    cart_two.add_item("Pen", 1.20, 10)
    cart_two.add_item("Backpack", 45.00)

    cart_one.show_cart()
    print()
    cart_two.show_cart()

    # Changing one cart must not affect the other
    print("\nRemoving 'Mouse' from Ali's cart...")
    cart_one.remove_item("Mouse")
    print()
    cart_one.show_cart()
    print()
    cart_two.show_cart()


if __name__ == "__main__":
    main()
