
def Ordering_system():
    print("What would you like to order? ")
    print("MENU ")
    print("1) Burger ")
    print("2) Pizza ")
    print("3) Quit ")

    choice = int(input("Please enter your choice: "))
    if choice == 1:
        print("1) Chicken R35 ")
        print("2) Beef R40 ")
        print("3) Vegan R45 ")
        flavor = int(input("Please enter your choice(flavor):"))
        if flavor == 1:
            price = 35
            item = "Chicken Burger"
        elif flavor == 2:
            price = 40
            item = "Beef Burger"
        elif flavor == 3:
            price = 45
            item = "Vegan Burger"
        else:
            print("Invalid input")
            return

    elif choice == 2:
        print("1) Small R25 ")
        print("2) Medium R50 ")
        print("3) Large R75 ")
        size = int(input("Please enter your choice(size):"))
        if size == 1:
            price = 25
            item = "Small Pizza"
        elif size == 2:
            price = 50
            item = "Medium Pizza"
        elif size == 3:
            price = 75
            item = "Large Pizza"
        else:
            print("Invalid input")
            return

    elif choice == 3:
        return

    else:
        print("Invalid input")
        return
    quantity = int(input("Please enter quantity: "))
    beverage_choice = input("Would you like a beverage? (yes/no): ")

    if beverage_choice.lower() == "yes":
        print("1) Cola R10")
        print("2) Juice R13")
        print("3) Coffee R16")
        beverage = int(input("Please enter your choice(beverage):"))

        if beverage == 1:
            beverage_price = 10
            beverage_item = "Cola"
        elif beverage == 2:
            beverage_price = 13
            beverage_item = "Juice"
        elif beverage == 3:
            beverage_price = 16
            beverage_item = "Coffee"
        else:
            print("Invalid input")
            return
    else:
        beverage_price = 0
        beverage_item = ""

    total_price = (price + beverage_price) * quantity
    
    file = open('C:/Users/user/Desktop/orders.txt', 'a')
    file.write(f"\n\nYou have ordered the following items:\n- {quantity} x {item} R{price}\n- {quantity} x {beverage_item}  R{beverage_price}  Total Amount = R{total_price}\n\nYour order will be delivered soon,Have a great day and enjoy your meal!")
    file.close()
    print("You have ordered the following items:")
    print(f"\n- {quantity} x {item} R{price}\n- {quantity} x {beverage_item} R{beverage_price} Total Amount = R{total_price}\n")
    print("Your order will be delivered soon,Have a great day and enjoy your meal!")

def main():
    Ordering_system()
main()