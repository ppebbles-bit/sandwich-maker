class Cashier:
    def __init__(self):
        pass

    def process_coins(self):
        print("Please insert coins.")
        try:
            quarters = int(input("how many quarters?: "))
            dimes = int(input("how many dimes?: "))
            nickels = int(input("how many nickels?: "))
            pennies = int(input("how many pennies?: "))
        except ValueError:
            print("Invalid input.")
            return 0.0

        total = (quarters * 0.25) + (dimes * 0.10) + (nickels * 0.05) + (pennies * 0.01)
        return round(total, 2)

    def transaction_result(self, coins, cost):
        if coins < cost:
            print(f"Sorry that's not enough money. Money refunded (${coins:.2f}).")
            return False

        change = round(coins - cost, 2)
        if change > 0:
            print(f"Here is ${change:.2f} in change.")
        return True
