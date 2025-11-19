print("Welcome to my Python program!")

try:
    price = input("What is the price of the item?")
    price = float(price)

    quantity = input("How many units were sold?")
    quantity = int(quantity)
    
except ValueError:
    print("Error: Please enter valid numbers for price and quantity.")
    exit()

total_sales = price * quantity

print(f"Total sales are: ${total_sales:.2f}")
