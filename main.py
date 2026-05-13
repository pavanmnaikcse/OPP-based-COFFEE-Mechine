from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money = MoneyMachine()

cost = 0
continue1 = True

while continue1:
    print(menu.get_items())

    order_name = input("enter the drink you want ")
    items = menu.find_drink(order_name)

    availability = coffee_maker.is_resource_sufficient(items)

    if availability:
        payment = money.make_payment(cost)

        if payment:
            coffee_maker.make_coffee(items)
        else:
            print("your have insufficient money ")
    else:
        print("sorry insufficient ingredients")

    choice = input(
        "enter a y if you want to check the ingredients quantity and and N to check the money "
    ).lower()

    if choice == 'y':
        print(coffee_maker.report())

    elif choice == "off":
        continue1 = False

    else:
        print(money.report())