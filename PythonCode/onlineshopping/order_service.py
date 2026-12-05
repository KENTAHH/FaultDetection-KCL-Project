from .discount_service import DiscountService, money

class OrderResult:
    def __init__(self, discount_result, delivery_option, delivery_fee, total_payable):
        self.discount_result = discount_result
        self.delivery_option = delivery_option
        self.delivery_fee = delivery_fee
        self.total_payable = total_payable

    def get_original_subtotal(self): return self.discount_result.original_subtotal
    def get_quantity_discount(self): return self.discount_result.quantity_discount
    def get_accessory_discount(self): return self.discount_result.accessory_discount
    def get_coupon_discount(self): return self.discount_result.coupon_discount
    def get_discounted_merchandise_total(self): return self.discount_result.final_total
    def get_delivery_fee(self): return self.delivery_fee
    def get_total_payable(self): return self.total_payable

class OrderService:
    def __init__(self, discount_service, delivery_service):
        if discount_service is None or delivery_service is None:
            raise ValueError("Services are required")
        self.discount_service = discount_service
        self.delivery_service = delivery_service

    def create_order(self, cart, customer_type, coupon_code, delivery_option):
        if cart is None or customer_type is None or delivery_option is None:
            raise ValueError("Cart, customer type and delivery option are required")
        if cart.is_empty():
            raise ValueError("Cannot create an order from an empty cart")
        result = self.discount_service.calculate_discount(cart.get_items(), customer_type, coupon_code)
        fee = self.delivery_service.calculate_delivery_fee(result.original_subtotal, customer_type, delivery_option)
        total = money(result.final_total + fee)
        return OrderResult(result, delivery_option, fee, total)
