from dataclasses import dataclass
from decimal import Decimal
from enum import Enum

class CustomerType(Enum):
    REGULAR = "REGULAR"
    PREMIUM = "PREMIUM"
    VIP = "VIP"

class ProductCategory(Enum):
    LAPTOP = "LAPTOP"
    ACCESSORY = "ACCESSORY"
    OTHER = "OTHER"

class DeliveryOption(Enum):
    STANDARD = "STANDARD"
    EXPRESS = "EXPRESS"

@dataclass
class Product:
    name: str
    price: Decimal
    stock: int
    category: ProductCategory = ProductCategory.OTHER

    def __post_init__(self):
        if self.name is None or not self.name.strip():
            raise ValueError("Product name cannot be null or empty")

        self.name = self.name.strip()

        if self.price is None or self.price < Decimal("0"):
            raise ValueError("Product price must be non-negative")

        if self.stock < 0:
            raise ValueError("Stock cannot be negative")

        if self.category is None:
            raise ValueError("Product category cannot be null")

    def set_price(self, price):
        if price is None or price < Decimal("0"):
            raise ValueError("Product price must be non-negative")

        self.price = price

    def set_stock(self, stock):
        if stock < 0:
            raise ValueError("Stock cannot be negative")

        self.stock = stock

    def reduce_stock(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if quantity > self.stock:
            raise ValueError("Insufficient stock")

        self.stock -= quantity

@dataclass
class CartItem:
    product: Product
    quantity: int

    def __post_init__(self):
        if self.product is None:
            raise ValueError("Product cannot be null")
        if self.quantity <= 0:
            raise ValueError("Quantity must be positive")

    def set_quantity(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.quantity = quantity

    def get_total_price(self):
        return self.product.price * self.quantity
