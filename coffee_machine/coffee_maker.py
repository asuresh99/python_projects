class CoffeeMaker:

    def __init__(self):
        self.resources = { 
        'Water': 300,
        'Milk': 200,
        'Coffee': 100
        }
        

    def report(self):
        print(f"Water: {self.resources['Water']}mL\nMilk: {self.resources['Milk']}mL\nCoffee: {self.resources['Coffee']}g")

    def is_resource_sufficient(self, drink):
        enough = True
        for k, v in drink.ingredients.items():
            if k == 'Water' and v > self.resources[k]:
                enough = False
                print(f'Not enough {k}')
            elif k == 'Milk' and v > self.resources[k]:
                enough = False
                print(f'Not enough {k}')
            elif k == 'Coffee' and v > self.resources[k]:
                enough = False
                print(f'Not enough {k}')

        return enough
    
    def make_coffee(self, order):
        for k, v in order.ingredients.items():
            if k == 'Water':
                self.resources[k] -= v
            elif k == 'Milk': 
                self.resources[k] -= v
            elif k == 'Coffee':
                self.resources[k] -= v
        print(f"Enjoy your {order.name}")


