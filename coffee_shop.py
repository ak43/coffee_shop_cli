# Coffee Shop App
# There is Menu showing items with their prices
# Clients can add items to their cart
# Clients can 'View' their order - with total price at the end
# Clients can 'Checkout' their order
# The owner can update the menu - add new item, update item price
# The shop owner can see their daily/ totol checkedout items and total revenue 




menu = {"Espresso": 40, "Latte": 50, "Cappuccino": 45, "Americano": 60}
order = {}

def menu_show(menu):
    sn = 1
    for key, value in menu.items():
        print(sn, ": ", key, " - ETB ", value)
        sn = sn +1

def coffee_menu():
    selected = None
    while selected is None:
        print("----- Coffee Menu -----")
        menu_show(menu)
        try:
            user_input = int(input("Enter your selection: "))
            if user_input < 1 or user_input > len(menu) + 2:
                print("Invalid Selection")
                selection = False
            else:
                selected = user_input
        except:
            print("Please enter valid number!" )
               
    return selected


selected = coffee_menu()
quantity = int(input("Enter the qauntity? "))
if selected == 1:
    order["Espresso"] = quantity
elif selected == 2:
    order["Latte"] = quantity
elif selected == 3:
    order["Cappuccino"] = quantity
elif selected == 2:
    order["Americano"] = quantity
else:
    print("Huh .... ")


# View order
def order_view():
    print(order)