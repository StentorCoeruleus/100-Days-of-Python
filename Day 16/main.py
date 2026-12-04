
from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

coffee_maker=CoffeeMaker()
menu=Menu()
money_machine=MoneyMachine()
machine_on=True

while machine_on:
    opening = input(f"What would you like? ({menu.get_items()})\n").lower()
    if opening == "report":
        coffee_maker.report()
        money_machine.report()
    elif opening=="off":
        machine_on=False
    else:
        drink=menu.find_drink(opening)
        if drink:
            enough_resources=coffee_maker.is_resource_sufficient(drink)
            if enough_resources:
                enough_money=money_machine.make_payment(drink.cost)
                if enough_money:
                    coffee_maker.make_coffee(drink)


