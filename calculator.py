def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price

# Prompt user for input
try:
    price = float(input("Enter the original price: "))
    discount = float(input("Enter the discount percentage: "))
    
    final_price = calculate_discount(price, discount)
    print(f"The final price after discount is: {final_price}")
except ValueError:
    print("Invalid input. Please enter numeric values for price and discount percentage.")
