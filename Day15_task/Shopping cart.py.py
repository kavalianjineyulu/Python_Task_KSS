
try:
    # Store items in a list
    cart = ["Apple", "Banana", "Orange", "Apple", "Mango"]

    # Remove duplicate items using set
    unique_cart = set(cart)

    print("Shopping Cart:", cart)
    print("Unique Items:", unique_cart)

    total_cost = 0

    # Store item prices
    prices = {
        "Apple": 20,
        "Banana": 10,
        "Orange": 30,
        "Mango": 50
    }

    # Calculate total cost using loop and condition
    for item in unique_cart:
        if item in prices:
            total_cost += prices[item]
            print(item, "=", prices[item])
        else:
            print("Item price not available:", item)

    print("Total Cost = Rs.", total_cost)

except (ValueError, TypeError) as e:
    print("Invalid input:", e)

except Exception as e:
    print("An error occurred:", e)
