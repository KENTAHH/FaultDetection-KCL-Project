import pytest
from decimal import Decimal
from onlineshopping import discount_service, models

#REPORT - HAVE GONE BY ASSUMPTIONS
REGULARS = models.CustomerType.REGULAR
VIPS = models.CustomerType.VIP
PREMIUMS = models.CustomerType.PREMIUM


def test_validation():
    invalid_customers = [None, "Steve", "Bob", 73]
    items = []
    
    
    for customer_type in invalid_customers:
            with pytest.raises(ValueError):
                discount_service.DiscountService._validate(None, items, customer_type) 
        
    
def test_money_value():
    incorrect_values = [None, "Fifteen", -15, 3.912318912]

    for value in incorrect_values:
        with pytest.raises(Exception):
            discount_service.money(value)



def test_quantity_rate():
    #Valued Tests
    customer_types = [VIPS, PREMIUMS, REGULARS]
    quantities = [-5, 2, 3, 4, 5, 6]


    for customer_type in customer_types:
        for quantity in quantities:          
            quantity_rate = discount_service.DiscountService._quantity_rate(None, quantity, customer_type)
            assert quantity_rate in [Decimal("0"), Decimal("0.05"), Decimal("0.10")], f"Unexpected discount rate for {customer_type}: {quantity_rate}. Expected discount rate:"

        

def test_coupon_discount_error():
    #Test for Errors
    coupon_codes = [None, 23, "   ", "Random Code"]
    original_subtotal = 0
    product_total = 0

    for i in range(0, len(coupon_codes)):
        coupon_code = coupon_codes[i]
        with pytest.raises(ValueError):
            discount_service.DiscountService._coupon_discount(None, coupon_code, REGULARS, original_subtotal, product_total)
 


#Testing the discounts

@pytest.mark.parametrize("coupon_code", ["DISCOUNT10", "VIP15"])
@pytest.mark.parametrize("customer_type", [REGULARS, VIPS])
@pytest.mark.parametrize("product_total", [50,100,150])

def test_coupon_discount_validity(coupon_code, customer_type, product_total):
    original_subtotal = 0
    
    coupon_validity = discount_service.DiscountService._coupon_discount(None, coupon_code, customer_type, original_subtotal, product_total)
    assert isinstance(coupon_validity, Decimal), f"Expected a Decimal, received {type(coupon_validity)}"
    assert coupon_validity >= 0, f"Discount should never be negative"

#DISCOUNT10 and VIP15 Discount Test

def test_DISCOUNT10_customer_discount():
    with pytest.raises(ValueError):
        discount_service.DiscountService._coupon_discount(None, "DISCOUNT10", REGULARS, None, Decimal("23.00")) == discount_service.money(min(Decimal("10.00"), Decimal("23.00")))
        f"Error Has Occurred"

def test_VIP_customer_discount():
    with pytest.raises(ValueError):
        discount_service.DiscountService._coupon_discount(None, "VIP15", REGULARS, None, Decimal("150.00")) == discount_service.money(min(Decimal("15.00"), Decimal("150.00")))
        f"Error Has Occurred"
    

def test_VIP_producttotal_discount():
    with pytest.raises(ValueError):
        discount_service.DiscountService._coupon_discount(None, "VIP15", VIPS, None, Decimal("50.00")) == discount_service.money(min(Decimal("15.00"), Decimal("50.00")))
        f"Error Has Occurred"


def test_discount_minimise():
    with pytest.raises(ValueError):
        discount_service.DiscountService._coupon_discount(None, "VIP15", VIPS, None, Decimal("0.00")) < 0
        f"Error Has Occurred"



@pytest.mark.parametrize("customer, quantity, discount", [
    (REGULARS, 3, Decimal("0")),
    (VIPS, 5, Decimal("0.10")),
    (PREMIUMS, 10, Decimal("0.05"))
])

def test_customer_discount(customer, quantity, discount):
    actual_discount = discount_service.DiscountService._quantity_rate(None, quantity, customer)
    assert actual_discount == discount, f"Expected {discount} for customer {customer}\nInstead received {actual_discount}"



    




""""


def validation_check_items():
    self = self
    items = None
    customer_type = models.CustomerType.REGULAR

    try:
        discount_service.DiscountService._validate(self, items, customer_type)   
        print("Error in Value")
    except ValueError:
        print("Correct")
    except:
        print("Error in Code")
    

def validation_check_customer_type():
    self = self
    items = "Test" #Error in the Code - I don't know what the items are and what the quantity is because there's nothing connecting items to Laptop, Accessory or Other
    customer_type = None

    try:
        discount_service.DiscountService._validate(self. items, customer_type)
        print("Error in Value")
    except ValueError:
        print("Correct")
    except:
        print("Error in Code")


##Check Items
def validation_check_item():
    self = self
    item = None

    customer_type = models.CustomerType.REGULAR

    try:
        discount_service.DiscountService._validate(self, items, customer_type)





def validation_check_product():


def validation_check_quantity():


def validation_check_price():

#====================================================================

def discount_check_customer_premium():
    customer_type = models.CustomerType.PREMIUM
    quantity = 3

    quantity_rate = discount_service.DiscountService._quantity_rate(self, quantity)

    if 

"""
