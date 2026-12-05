from decimal import Decimal, ROUND_HALF_UP
from .models import CartItem

def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

class ShoppingCart:
    def __init__(self):
        self._items = []

    def add_product(self, product, quantity):
        if product is None:
            raise ValueError("Product cannot be null")

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > product.stock:
            raise ValueError(f"Insufficient stock for product: {product.name}")

        existing = next((i for i in self._items if i.product is product), None)

        if existing:
            new_quantity = existing.quantity + quantity
            if new_quantity > product.stock:
                raise ValueError(f"Insufficient stock for product: {product.name}")
            existing.set_quantity(new_quantity)
        else:
            self._items.append(CartItem(product, quantity))

    def remove_product(self, product):
        if product is None:
            raise ValueError("Product cannot be null")
        item = next((i for i in self._items if i.product is product), None)
        if item is None:
            raise ValueError("Product is not in the cart")
        self._items.remove(item)

    def update_quantity(self, product, quantity):
        if product is None:
            raise ValueError("Product cannot be null")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity > product.stock:
            raise ValueError(f"Insufficient stock for product: {product.name}")
        item = next((i for i in self._items if i.product is product), None)
        if item is None:
            raise ValueError("Product is not in the cart")
        item.set_quantity(quantity)

    @property
    def items(self):
        return tuple(self._items)

    def get_items(self):
        return self.items

    def get_number_of_items(self):
        return len(self._items)

    def get_total_quantity(self):
        return sum(i.quantity for i in self._items)

    def calculate_subtotal(self):
        return money(sum((i.product.price * i.quantity for i in self._items), Decimal("0")))

    def is_empty(self):
        return not self._items

    def clear(self):
        self._items.clear()
