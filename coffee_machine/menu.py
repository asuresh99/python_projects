class MenuItem:
    
    def __init__(self, name, cost, water, coffee, milk):
        self.name = name 
        self.cost = cost
        self.ingredients = {'Water': water,'Coffee': coffee, 'Milk': milk}
        

class Menu:
    
    def __init__(self):
        self.menu = [MenuItem(name = 'espresso', cost = 1.5, water = 50, coffee = 18, milk = 0), 
                     MenuItem(name = 'latte', cost = 2.5, water = 200, coffee = 24, milk = 150),
                     MenuItem(name = 'cappuccino', cost = 3.0, water = 200, coffee = 24, milk = 100)
        ]

    def get_items(self):
        return 'espresso/latte/cappuccino'

    def find_drink(self, order_name):
        for n in self.menu:
            if n.name == order_name:
                return n 
            