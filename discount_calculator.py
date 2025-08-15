# Question 1 solution
# Function for calculating discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        return price


# question 2 solution: main program
try:
    # prompt the user for inputs
    original_price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calling the function
    final_price = calculate_discount(original_price, discount_percent)

    # Display the result
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    else:
        print(f"discount not applied. Final price: {final_price:.2f}")

except ValueError:
    print("Please enter valid numbers for price and discount.")
