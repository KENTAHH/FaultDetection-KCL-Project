import pytest
from onlineshopping import models

REGULARS = models.CustomerType.REGULAR
VIPS = models.CustomerType.VIP
PREMIUMS = models.CustomerType.PREMIUM

LAPTOPS = models.ProductCategory.LAPTOP
ACCESSORIES = models.ProductCategory.ACCESSORY
OTHERS = models.ProductCategory.OTHER

STANDARD_DELIVERY = models.DeliveryOption.STANDARD
EXPRESS_DELIVERY = models.DeliveryOption.EXPRESS


def test_stock():
    with pytest.raises(ValueError):
        models.Product.set_stock(None, -10)


def test_customer_assignment():
    customer1 = REGULARS
    assert customer1 == models.CustomerType.REGULAR
    assert customer1 != models.CustomerType.VIP
    assert customer1 != models.CustomerType.PREMIUM

    customer1 = VIPS
    assert customer1 != models.CustomerType.REGULAR
    assert customer1 == models.CustomerType.VIP
    assert customer1 != models.CustomerType.PREMIUM

    customer1 = PREMIUMS
    assert customer1 != models.CustomerType.REGULAR
    assert customer1 != models.CustomerType.VIP
    assert customer1 == models.CustomerType.PREMIUM


def test_product_assignment():
    product1 = LAPTOPS
    assert product1 == models.ProductCategory.LAPTOP
    assert product1 != models.ProductCategory.ACCESSORY
    assert product1 != models.ProductCategory.OTHER

    product1 = ACCESSORIES
    assert product1 != models.ProductCategory.LAPTOP
    assert product1 == models.ProductCategory.ACCESSORY
    assert product1 != models.ProductCategory.OTHER

    product1 = OTHERS
    assert product1 != models.ProductCategory.LAPTOP
    assert product1 != models.ProductCategory.ACCESSORY
    assert product1 == models.ProductCategory.OTHER  
    
    
    
def test_delivery_options():
    delivery1 = STANDARD_DELIVERY
    assert delivery1 == models.DeliveryOption.STANDARD
    assert delivery1 != models.DeliveryOption.EXPRESS
    
    delivery1 = EXPRESS_DELIVERY
    assert delivery1 != models.DeliveryOption.STANDARD
    assert delivery1 == models.DeliveryOption.EXPRESS


def test_delivery_option_support():
    delivery1 = "Spaghetti-Noodles"

    with pytest.raises(ValueError):
        if isinstance(delivery1, models.DeliveryOption) == True:
            f"Error!"
    


    
        
    
            

    





    
 