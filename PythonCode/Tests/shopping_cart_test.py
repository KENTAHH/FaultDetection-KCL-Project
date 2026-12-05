import pytest
from onlineshopping import shopping_cart, models
from decimal import Decimal

laptop = models.ProductCategory.LAPTOP
accessory = models.ProductCategory.ACCESSORY
other = models.ProductCategory.OTHER



def test_add_product():
    cart = shopping_cart.ShoppingCart()
    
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

    #Test that product is none
    with pytest.raises(ValueError):
         shopping_cart.ShoppingCart.add_product(None, None, 10)
    

    #Test that the quantity is greater than 0
    numbers = [-10, -4, -1, 0]
    for quantity in numbers:
        with pytest.raises(ValueError):
            shopping_cart.ShoppingCart.add_product(None, product1, quantity)
    

    #Test that the quantity is smaller than the stock
    with pytest.raises(ValueError):
         shopping_cart.ShoppingCart.add_product(None, product1, 25)


#Check that if the stock


def test_remove_product():
    cart = shopping_cart.ShoppingCart()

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
    
    shopping_cart.ShoppingCart()
    shopping_cart.ShoppingCart.add_product(cart, product1, 3)
    shopping_cart.ShoppingCart.add_product(cart, product2, 3)
    shopping_cart.ShoppingCart.add_product(cart, product3, 1)


    with pytest.raises(Exception):
        shopping_cart.ShoppingCart.remove_product(cart, None)



def test_update_quantity():
    cart = shopping_cart.ShoppingCart()
    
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
    
    shopping_cart.ShoppingCart()
    with pytest.raises(Exception):
        shopping_cart.ShoppingCart.update_quantity(None, None, 10)
    
    with pytest.raises(Exception):
        shopping_cart.ShoppingCart.update_quantity(None, product1, None)

    with pytest.raises(Exception):
        shopping_cart.ShoppingCart.update_quantity(None, product3, 100)

   







""""

def add_product_NONE_test():
    self = self
    product = None
    quantity = 1

    try:
        none_testing = shopping_cart.ShoppingCart.add_product(self, product, quantity)
    except ValueError:
        print("Correct Test for None")
        return
    except Exception:
        print("Ulterior Error of Code")
        return
    
    if none_testing:
        print("Error - Code has gone through")
    else:
        print("Another One")


def add_product_quantity_error_test():
    self = self
    product = models.ProductCategory.LAPTOP
    quantity = -10

    try:
        error_testing = shopping_cart.ShoppingCart.add_product(self, product, quantity)
    except ValueError:
        print("Correct Test for Incorrect")
        return
    except Exception:
        print("Ulterior Error of Code")
        return
    
    if error_testing:
        print("Error - Code has gone through")
    else:
        print("Another One")



def add_product_quantity_boundary_test():
    self = self
    product = models.ProductCategory.LAPTOP
    quantity = -1

    try:
        boundary_testing = shopping_cart.ShoppingCart.add_product(self, product, quantity)
    except ValueError:
        print("Correct Test for Boundary")
        return
    except Exception:
        print("Ulterior Error of Code")
        return
    
    if boundary_testing:
        print("Error - Code has gone through")
    else:
        print("Another One")


def add_product_quantity_zero_test():
    self = self
    product = models.ProductCategory.LAPTOP
    quantity = 0

    zero_testing = shopping_cart.ShoppingCart.add_product(self, product, quantity)

    if zero_testing:
        print("Correct")
    else:
        print("Error in Code")


def add_product_quantity_accept_test():
    self = self
    product = models.ProductCategory.LAPTOP
    quantity = 1

    accept_testing = shopping_cart.ShoppingCart.add_product(self, product, quantity)

    if accept_testing:
        print("Correct")
    else:
        print("Error in Code")


"""