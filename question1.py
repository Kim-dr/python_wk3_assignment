
#defining the function
def calculate_discount(price,discount_percent):
    

#conditional statements to check if the discount is >=20%
    if discount_percent>20:
        discount_amount=price*(discount_percent/100)
        final_price=price-discount_amount
        return final_price
    else:
        return price

#calling the function 
print(calculate_discount(2000,25))
print (calculate_discount(300,15))