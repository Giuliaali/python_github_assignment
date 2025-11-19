# This program calculates total sales based on price and quantity.

print("Welcome to my Python program!")

try:
    # Ask the user for a price and trun it into a number
    price = input("What is the price of the item?")
    price = float(price)

    # Ask how many units were sold and turn it into a whole number
    quantity = input("How many units were sold?")
    quantity = int(quantity)

except ValueError:
    # If the user types something that is not a number, show an error and stop the program
    print("Error: Please enter valid numbers for price and quantity.")
    exit()

# Multiply price and quantity to get total sales
total_sales = price * quantity

# Show the final resutl with two decimal places
print(f"Total sales are: ${total_sales:.2f}")
