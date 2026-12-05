import pytest
from onlineshopping import order_service, models, shopping_cart, delivery_service, discount_service
from decimal import Decimal

dis_service = discount_service.DiscountService()
del_service = delivery_service.DeliveryService()

orderservice = order_service.OrderService(dis_service, del_service)



REGULARS = models.CustomerType.REGULAR
VIPS = models.CustomerType.VIP
PREMIUMS = models.CustomerType.PREMIUM

STANDARD = delivery_service.STANDARD_FEE
EXPRESS = delivery_service.EXPRESS_FEE
THRESHOLD = delivery_service.FREE_THRESHOLD

laptop = models.ProductCategory.LAPTOP
accessory = models.ProductCategory.ACCESSORY
other = models.ProductCategory.OTHER



def test_create_order_invalid():
    cart = shopping_cart.ShoppingCart()
    product2 = models.Product(
        name="test2",
        price=Decimal("150.00"),
        stock=23,
        category=other
    )

    #Cart is None
    with pytest.raises(ValueError):
        order_service.OrderService.create_order(None, None, REGULARS, None, models.DeliveryOption.STANDARD)
    
    #An Empty Cart
    with pytest.raises(ValueError):
        order_service.OrderService.create_order(None, cart, REGULARS, None, models.DeliveryOption.STANDARD)

    shopping_cart.ShoppingCart.add_product(cart, product2, 3)

    #Customer Type is None
    with pytest.raises(ValueError):
        order_service.OrderService.create_order(None, cart, None, None, models.DeliveryOption.STANDARD)

    with pytest.raises(ValueError):
        order_service.OrderService.create_order(None, cart, REGULARS, None, None)



#===============================================================================
#The Last test to do is Prime Path Coverage - Points 12, 13, 14


@pytest.mark.parametrize("customer, delivery_option, threshold, discount", [
    (REGULARS, STANDARD, Decimal("80.00"), Decimal("0.00")), #free delivery
    (REGULARS, EXPRESS, Decimal("50.00"), Decimal("0.00")), #Express
    (VIPS, STANDARD, Decimal("50.00"), Decimal("0.00")), #Free Delivery
    (PREMIUMS, STANDARD, Decimal("75.00"), Decimal("0.00")) #Free delivery, discount10

])

def test_prime_path_delivery(customer, delivery_option, threshold, discount):
    product1 = models.Product(
         name="test",
         price=Decimal("500.00"),
         stock=15,
         category=laptop
    )

    product2 = models.Product(
        name="test2",
        price=Decimal("150.00"),
        stock=23,
        category=other
    )

    product3 = models.Product(
        name="test3",
        price=Decimal("25.00"),
        stock=3,
        category=accessory
    )

    cart2 = shopping_cart.ShoppingCart()
    shopping_cart.ShoppingCart.add_product(cart2, product1, 5)
    shopping_cart.ShoppingCart.add_product(cart2, product2, 5)
    shopping_cart.ShoppingCart.add_product(cart2, product3, 1)
    
    
    delivery = orderservice.create_order(cart2, customer, None, delivery_option)
    delivery_discount = delivery.get_delivery_fee()
    assert delivery_discount == discount, f"Expected {discount}, but instead received {delivery_discount}"


#===============================================================================


@pytest.mark.parametrize("customer, delivery_option, coupon_code, threshold, discount", [
    
    (REGULARS, STANDARD, "DISCOUNT10", Decimal("50.00"), Decimal("10.00")),
    (VIPS, STANDARD, "DISCOUNT10", Decimal("50.00"), Decimal("10.00")),
    (VIPS, STANDARD, "VIP15", Decimal("50.00"), Decimal("15.00")),
    (PREMIUMS, STANDARD, "DISCOUNT10", Decimal("50.00"), Decimal("10.00"))
])


def test_prime_path_coupon(customer, delivery_option, coupon_code, threshold, discount):
    product1 = models.Product(
         name="test",
         price=Decimal("500.00"),
         stock=15,
         category=laptop
    )

    product2 = models.Product(  
        name="test2",
        price=Decimal("150.00"),
        stock=23,
        category=other
    )

    product3 = models.Product(
        name="test3",
        price=Decimal("25.00"),
        stock=3,
        category=accessory
    )

    cart3 = shopping_cart.ShoppingCart()
    shopping_cart.ShoppingCart.add_product(cart3, product1, 5)
    shopping_cart.ShoppingCart.add_product(cart3, product2, 5)
    shopping_cart.ShoppingCart.add_product(cart3, product3, 1)
    
    coupon = orderservice.create_order(cart3, customer, coupon_code, delivery_option)
    coupon_discount = coupon.get_coupon_discount()
    assert coupon_discount == discount, f"Expected {discount}, but instead received {coupon_discount}"



def test_prime_path():
    shopping = shopping_cart.ShoppingCart()
    product = models.Product(name="test", price=Decimal("150.00"), stock=25, category=laptop)

    shopping_cart.ShoppingCart.add_product(shopping, product, 1)
    order1 = orderservice.create_order(shopping, REGULARS, "DISCOUNT10", STANDARD)

    assert order1.get_total_payable() == Decimal("140.00"), f"Incorrect Discount! Expected discount is {Decimal("140")}, but actually received {order1}"








