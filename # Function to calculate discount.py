# Function to calculate discount
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount if the discount is 20% or higher.
    Otherwise, returns the original price.
    
    Args:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage.
    
    Returns:
    float: The final price after discount (or original if no discount applied).
    """
    if discount_percent >= 20:
        # Apply discount: final_price = price * (1 - discount_percent / 100)
        final_price = price * (1 - discount_percent / 100)
        return final_price
    else:
        # No discount applied
        return price

# Main program: Get user input and use the function
if __name__ == "__main__":
    # Prompt user for inputs
    original_price = float(input("Enter the original price of the item: "))
    discount_percentage = float(input("Enter the discount percentage: "))
    
    # Calculate and print the final price
    final_price = calculate_discount(original_price, discount_percentage)
    if discount_percentage >= 20:
        print(f"Final price after {discount_percentage}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${original_price:.2f}")
