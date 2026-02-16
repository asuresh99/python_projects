class MoneyMachine:

    coins = {'Quarters': 0.25, 'Dimes': 0.10, 'Nickels': 0.05, 'Pennies': 0.01}

    def __init__(self):
        self.money = 0

    def report(self):
        print(f'Money: ${self.money}')

    def make_payment(self, cost):
        total = 0
        for k, v in self.coins.items():
            total += (int(input(f'{k}: ')) * v)

        if total < cost:
            print('Insufficient Funds')
            return False
        else:
            if total > cost:
                print(f"Your change: {round(total - cost, 2)}")
            self.money += cost
            return True
