import re
import datetime
def name_validator(name):
    if re.match("^[A_Z][a-zA-Z]{2,17}$", name):
        return name
    else:
        raise ValueError("Invalid Name")

def status_validator(status):
    if status=="gave"or status=="got":
        return status
    else:
        raise ValueError("Invalid Status")

def date_validator(date):
    if datetime.strptime(date, "%Y-%m-%d-%H-%M"):
        return date
    else:
        raise ValueError("Invalid Date")

def price_validator(price):
    if  re.match("^[1-9][0-9]{2,18}$", price):
        return price
    else:
        raise ValueError("Invalid Price")
def quantity_validator(quantity):
    if re.match("^[1-9][0-9]{2,7}$", quantity):
        return quantity
    else:
          raise ValueError("Invalid Quantity")
def got_from(x):
    if x==""or re.match("^[A-Z]]{1}$", x):
        return x
    else:
        raise ValueError("Invalid Got From Value")

def gave_to(x):
    if x==""or re.match("^[A-Z]]{1}$", x):
        return x
    else:
        raise ValueError("Invalid Gave to Value")