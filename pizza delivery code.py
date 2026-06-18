TotalCost = 0

# Prices
print("These are the prices(£) for sizes, toppings and delivery charge")
pizza_prices = {"small": 3.25, "medium": 5.50, "large": 7.15}
topping_prices = {"1 topping": 0.75, "2 toppings": 1.35, "3 toppings": 2.00, "4+ toppings": 2.50}
print(pizza_prices)
print(topping_prices)
print("Enter your details below for the order")


def customer_details():
    name = input("Name: ")
    address = input("Address: ")
    phone = int(input("Phone Number: "))
    return name, address, phone

customer_details()

def order_details():
    quantity = int(input("Enter quantity of pizzas: "))
    sizes = []
    toppings = []
    for num_pizzas in range(quantity):
        size = input(f"Enter size for pizza {num_pizzas + 1} (Small/Medium/Large): ")
        sizes.append(size)
        if size == "Small":
            TotalCost = TotalCost + 3.25
        elif size == "Medium":
            TotalCost = TotalCost + 5.50
        elif size == "Large":
            TotalCost = TotalCost + 7.15

        print("How many toppings would you like for this pizza?")
        QtyOfToppings = int(input())
        for i in range(0,QtyOfToppings):
            topping = input("What topping would you like?")
            toppings.append(topping)
            if QtyOfToppings == "1":
                TotalCost = TotalCost + 0.75
            elif QtyOfToppings == "2":
                TotalCost = TotalCost + 1.35
            elif QtyOfToppings == "3":
                TotalCost = TotalCost + 2.00
            elif QtyOfToppings == "4+":
                TotalCost = TotalCost + 2.50

    return quantity, sizes,


order_details()


