import data
from sandwich_maker_modular import SandwichMaker
from cashier_modular import Cashier

resources = data.resources
recipes = data.recipes

sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()


def report():
    print("Current resources:")
    for k, v in sandwich_maker_instance.machine_resources.items():
        print(f"{k}: {v}")


def main():
    is_on = True

    while is_on:
        choice = input("What would you like? (small/medium/large) or 'report' or 'off': ").strip().lower()

        if choice == "off":
            is_on = False
            continue

        if choice == "report":
            report()
            continue

        if choice not in recipes:
            print("Invalid choice.")
            continue

        sandwich = recipes[choice]
        ingredients = sandwich["ingredients"]
        cost = sandwich["cost"]

        if not sandwich_maker_instance.check_resources(ingredients):
            continue

        print(f"That will be ${cost:.2f}.")
        payment = cashier_instance.process_coins()

        if cashier_instance.transaction_result(payment, cost):
            sandwich_maker_instance.make_sandwich(choice, ingredients)
            print(f"Here is your {choice} sandwich. Enjoy!")


if __name__ == "__main__":
    main()
