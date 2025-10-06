
class Ware_house_transaction:
    def __init__(self,name,name_of_product,quantity,price,purchase_date,got_from,gave_to):
        self.name = name
        self.name_of_product = name_of_product
        self.quantity = quantity
        self.price = price
        self.purchase_date = purchase_date
        self.got_from = got_from
        self.gave_to = gave_to

def __repr__(self):
    return f"{self.__dict__}"