# defining the function
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# prompting the user to enter values
price = float(input("Enter the original price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# calculating final price after values are inserted
final_price = calculate_discount(price, discount_percent)

# printing the result
if discount_percent >= 20:
    print(f"The final price after discount is: {final_price}")
else:
    print(f"No discount applied. The price remains: {final_price}")
