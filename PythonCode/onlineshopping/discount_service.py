from decimal import Decimal, ROUND_HALF_UP
from .models import CustomerType, ProductCategory

ZERO = Decimal("0.00")
def money(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

class DiscountResult:
    def __init__(self, original_subtotal, quantity_discount, accessory_discount, coupon_discount, final_total):
        self.original_subtotal = original_subtotal
        self.quantity_discount = quantity_discount
        self.accessory_discount = accessory_discount
        self.coupon_discount = coupon_discount
        self.final_total = final_total

class DiscountService:
    def calculate_discount(self, items, customer_type, coupon_code=None):
        self._validate(items, customer_type)
        original = money(sum((i.product.price * i.quantity for i in items), Decimal("0")))
        quantity_discount = money(self._quantity_discount(items, customer_type))
        after_quantity = money(max(ZERO, original - quantity_discount))
        accessory_discount = money(self._accessory_discount(items, customer_type))
        product_total = money(max(ZERO, after_quantity - accessory_discount))
        coupon_discount = self._coupon_discount(coupon_code, customer_type, original, product_total)
        final_total = money(max(ZERO, product_total - coupon_discount))
        return DiscountResult(original, quantity_discount, accessory_discount, coupon_discount, final_total)

    def _validate(self, items, customer_type):
        if items is None or customer_type is None:
            raise ValueError("Items and customer type are required")
        for item in items:
            if item is None or item.product is None:
                raise ValueError("Cart item and product are required")
            if item.quantity <= 0 or item.product.price < 0:
                raise ValueError("Quantity must be positive and price non-negative")

    def _quantity_rate(self, quantity, customer_type):
        if customer_type == CustomerType.VIP and quantity >= 3:
            return Decimal("0.10")

        if customer_type == CustomerType.PREMIUM and quantity >= 3:
            return Decimal("0.05")

        if customer_type == CustomerType.REGULAR and quantity > 5:
            return Decimal("0.05")

        return Decimal("0")

    def _quantity_discount(self, items, customer_type):
        discount = Decimal("0")
        for item in items:
            product = item.product
            if product.category == ProductCategory.ACCESSORY:
                continue
            discount += product.price * item.quantity * self._quantity_rate(item.quantity, customer_type)
        return discount

    def _accessory_discount(self, items, customer_type):
        total = Decimal("0")
        for item in items:
            product = item.product
            if product.category != ProductCategory.ACCESSORY or item.quantity < 3:
                continue

            original_line_total = product.price * item.quantity
            total += money(original_line_total * Decimal("0.10"))
        return money(total)

    def _coupon_discount(self, coupon_code, customer_type, original_subtotal, product_total):
        coupon = "" if coupon_code is None else coupon_code.strip()
        if coupon == "DISCOUNT10":
            if product_total >= Decimal("100.00"):
                return money(min(Decimal("10.00"), product_total))
            return ZERO

        if coupon == "VIP15":
            if customer_type == CustomerType.VIP and product_total >= Decimal("150.00"):
                return money(min(Decimal("15.00"), product_total))
            return ZERO

        if coupon:
            raise ValueError("Invalid coupon")
        return ZERO
