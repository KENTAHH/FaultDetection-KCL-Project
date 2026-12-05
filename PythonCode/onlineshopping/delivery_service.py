from decimal import Decimal, ROUND_HALF_UP
from models import CustomerType, DeliveryOption

STANDARD_FEE = Decimal("4.99")
EXPRESS_FEE = Decimal("9.99")
FREE_THRESHOLD = Decimal("75.00")

class DeliveryService:
    def calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option):
        if discounted_merchandise_total is None or customer_type is None or option is None:
            raise ValueError("Merchandise total, customer type and option are required")

        if discounted_merchandise_total < 0:
            raise ValueError("Merchandise total cannot be negative")

        if customer_type == CustomerType.VIP:
            return Decimal("0.00")

        if option == DeliveryOption.EXPRESS:
            return EXPRESS_FEE

        if discounted_merchandise_total >= FREE_THRESHOLD:
            return Decimal("0.00")

        return STANDARD_FEE





 

