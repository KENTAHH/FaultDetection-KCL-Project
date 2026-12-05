import pytest
from onlineshopping import delivery_service, models
from decimal import Decimal




print(delivery_service.STANDARD_FEE)

#Correct Test to Return Standard Fee

#Boundary Testing
def test_discount_merchandise():
    invalid_items = [None, -1]
    valid_items = [0, 1, 10]

    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD

    for discounted_merchandise_total in invalid_items:
       with pytest.raises(ValueError):
            delivery_service.DeliveryService.calculate_delivery_fee(None, discounted_merchandise_total, customer_type, option)
        
        
        
    for discounted_merchandise_total in valid_items:
        try:
            delivery_service.DeliveryService.calculate_delivery_fee(None, discounted_merchandise_total, customer_type, option)
        except Exception:
            pytest.fail(f"Unexpected error caused by {discounted_merchandise_total}")
            

        

#Customer Type Testing
def test_customer_type():
    discount_merchandise_total = 1
    customers = [models.CustomerType.REGULAR, models.CustomerType.VIP]
    option = delivery_service.DeliveryOption.STANDARD


    with pytest.raises(ValueError):
        delivery_service.DeliveryService.calculate_delivery_fee(None, discount_merchandise_total, None, option)

    with pytest.raises(ValueError):
        delivery_service.DeliveryService.calculate_delivery_fee(None, discount_merchandise_total, models.CustomerType.VIP, option) != Decimal("0.00")

    for customer_type in customers:
        try:
            delivery_service.DeliveryService.calculate_delivery_fee(None, discount_merchandise_total, customer_type, option)
        except Exception:
            pytest.fail(f"Unexpected error caused by {customer_type}")



#Option Testing
def test_option():
    discount_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    options = [delivery_service.DeliveryOption.STANDARD, delivery_service.DeliveryOption.EXPRESS]

    with pytest.raises(ValueError):
        delivery_service.DeliveryService.calculate_delivery_fee(None, discount_merchandise_total, customer_type, None)
    

    for option in options:
        try:
            delivery_service.DeliveryService.calculate_delivery_fee(None, discount_merchandise_total, customer_type, option)
        except Exception:
            pytest.fail(f"Unexpected Error caused by {option}")          



def test_express_delivery_rate():
    with pytest.raises(ValueError):
        if delivery_service.DeliveryService.calculate_delivery_fee(None, 10, models.CustomerType.REGULAR, delivery_service.DeliveryOption.EXPRESS) == Decimal("137812412.11"):
            f"Error Has Occurred"





#REFACTORING
"""

#Boundary Value Testing
def discount_merchandise_total_NONE_test():
    self = self
    discounted_merchandise_total = None
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD
    
    #Check if the expected output is returned
    try:
        none_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Test Correct - ValueError Raised")
        return
    except Exception:
        print("Ulterior Error has occured")
        return

    if none_testing:
        print("Error in the program - this should not have gotten through")
    else:
        print("Continue")


def discount_merchandise_total_negative_test():
    self = self
    discounted_merchandise_total = -1
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD
    
    #Check if the expected output is returned
    try:
        negative_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Test Correct")
    except Exception:
        print("Ulterior Error has occured")

    if negative_testing:
        print("Error in the program")
    else:
        print("Continue")



def discounted_merchandise_total_zero_test():
    self = self
    discounted_merchandise_total = 0
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD
    
    try:
        zero_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Test Correct")
        return
    except Exception:
        print("Ulterior Error has Occurred")

    if zero_testing:
        print("Error in the program")
    else:
        print("Continue")




def discounted_merchandise_total_one_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD
    
    
    try:
        one_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Error in Value")
        return
    except Exception:
        print("Error in Code")
        return
    
    if one_testing:
        print("Continue")
    else:
        print("Error")


def discounted_merchandise_total_positive_test():
    self = self
    discounted_merchandise_total = 10
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD
    
    
    try:
        positive_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Error in Value")
        return
    except Exception:
        print("Error in Code")
        return
    
    if positive_testing:
        print("Continue")
    else:
        print("Error")


"""



#REFACTORING
"""
#Customer Type Testing
def customer_type_vip_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.VIP
    option = delivery_service.DeliveryOption.STANDARD

    
    #Check if the output given is the output expected - check if the exception is not raised
    customer_vip_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)

    if customer_vip_testing == Decimal("0.00"):
        print("Correct")
    else:
        print("Error")


 

def customer_type_regular_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD

    customer_regular_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    #Check if the output given is the output expected - check if the exception is not raised

    if customer_regular_testing == delivery_service.STANDARD_FEE:
        print("Correct")
    else:
        print("Error")




def customer_type_NONE_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = None
    option = delivery_service.DeliveryOption.STANDARD


    #Check if the output given is the output expected - check if the exception is not raised
    try:
        customer_NONE_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Test Correct")
        return
    except Exception:
        print("Error in Code")
        return
    
    if customer_NONE_testing:
        print("Error")
    else:
        print("Continue")
    

""" 


#REFACTORING
""""
def option_express_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.EXPRESS

    express_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)

    if express_testing == delivery_service.EXPRESS_FEE:
        print("Test Correct")
    else:
        print("Error in Test")




def option_other_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    option = delivery_service.DeliveryOption.STANDARD

    standard_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)

    if standard_testing == delivery_service.STANDARD_FEE:
        print("Test Correct")
    else:
        print("Error in Test")

    
def option_NONE_test():
    self = self
    discounted_merchandise_total = 1
    customer_type = models.CustomerType.REGULAR
    option = None


    try:
        none_option_testing = delivery_service.DeliveryService.calculate_delivery_fee(self, discounted_merchandise_total, customer_type, option)
    except ValueError:
        print("Test Correct")
        return
    except Exception:
        print("Error in Code")
        return

    if none_option_testing:
        print("Error")
    else:
        print("Continue")

"""
#Discount Testing







