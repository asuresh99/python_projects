# Coffee Machine (OOP)

import coffee_maker
import menu
import money_machine

menu1 = menu.Menu()
coffee1 = coffee_maker.CoffeeMaker()
money1 = money_machine.MoneyMachine()

while True:

    action = input(f'Please choose your drink -> {menu1.get_items()}: ').lower()

    if action == 'off':
        break

    elif action == 'report':
        coffee1.report()
        money1.report()
        continue

    
    drink = menu1.find_drink(action)

    if drink is None:
        print("Sorry, I didn't understand that try again.")
        continue

    else:
        enough_resources = coffee1.is_resource_sufficient(drink)
        if enough_resources:
            enough_money = money1.make_payment(drink.cost) 
            if enough_money:
                coffee1.make_coffee(drink)

        
