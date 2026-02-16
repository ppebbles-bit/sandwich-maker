class SandwichMaker:
    def __init__(self, resources):
        self.machine_resources = resources

    def check_resources(self, ingredients):
        for item, needed in ingredients.items():
            available = self.machine_resources.get(item, 0)
            if available < needed:
                print(f"Sorry there is not enough {item}.")
                return False
        return True

    def make_sandwich(self, sandwich_size, order_ingredients):
        for item, needed in order_ingredients.items():
            self.machine_resources[item] -= needed
