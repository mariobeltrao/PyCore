menu = {
    "espresso": {
        "ingredients": {"Water": 50, "Milk": 0, "Coffee": 18},
        "cost": 1.50,
    },
    "latte": {
        "ingredients": {"Water": 50, "Milk": 150, "Coffee": 18},
        "cost": 2.50,
    },
    "cappuccino": {
        "ingredients": {"Water": 50, "Milk": 100, "Coffee": 18},
        "cost": 3.00,
    },
}

resources = {"Water": 1000, "Milk": 500, "Coffee": 300}
profit = 0

WIDTH = 44
UNITS = {"Water": "ml", "Milk": "ml", "Coffee": "g"}


# ---------- Helpers de formatação ----------
def line(char="─"):
    print(char * WIDTH)


def title(text):
    print()
    print("╔" + "═" * (WIDTH - 2) + "╗")
    print("║" + text.center(WIDTH - 2) + "║")
    print("╚" + "═" * (WIDTH - 2) + "╝")


def info(msg):
    print(f"  ℹ️  {msg}")


def success(msg):
    print(f"  ✅ {msg}")


def error(msg):
    print(f"  ❌ {msg}")


# ---------- Lógica da máquina ----------
def print_menu():
    title("☕  COFFEE MACHINE  ☕")
    for name, data in menu.items():
        print(f"  {name.capitalize():<12} ${data['cost']:>5.2f}")
    line()
    print("  Commands: report | off")
    line()


def is_resource_sufficient(order_ingredients):
    """Return True if every ingredient is available."""
    for item, amount in order_ingredients.items():
        if amount > resources[item]:
            error(f"Sorry, there is not enough {item}.")
            return False
    return True


def ask_int(prompt):
    """Ask for a non-negative integer, repeating until valid."""
    while True:
        try:
            value = int(input(f"    {prompt}"))
            if value < 0:
                raise ValueError
            return value
        except ValueError:
            error("Please enter a whole number (0 or more).")


def process_coins():
    """Return the total calculated from the coins inserted."""
    print()
    info("Please insert coins:")
    total = ask_int("Quarters ($0.25): ") * 0.25
    total += ask_int("Dimes    ($0.10): ") * 0.10
    total += ask_int("Nickels  ($0.05): ") * 0.05
    total += ask_int("Pennies  ($0.01): ") * 0.01
    return round(total, 2)


def is_transaction_successful(money_received, drink_cost):
    """Return True if the payment is accepted, False otherwise."""
    global profit
    print()
    print(f"  Inserted: ${money_received:.2f}  |  Price: ${drink_cost:.2f}")
    if money_received >= drink_cost:
        change = round(money_received - drink_cost, 2)
        if change > 0:
            info(f"Here is ${change:.2f} in change.")
        profit += drink_cost
        return True
    error("Not enough money. Money refunded.")
    return False


def make_coffee(drink_name, order_ingredients):
    """Deduct the required ingredients from the resources."""
    for item, amount in order_ingredients.items():
        resources[item] -= amount
    print()
    success(f"Here is your {drink_name} ☕  Enjoy!")


def print_report():
    title("📊  REPORT")
    for resource, amount in resources.items():
        print(f"  {resource:<10} {amount:>6} {UNITS[resource]}")
    line()
    print(f"  {'Money':<10} ${profit:>6.2f}")
    line()


# ---------- Programa principal ----------
print_menu()
is_on = True
while is_on:
    print()
    choice = input("👉 What would you like? ").lower().strip()

    if choice == "off":
        is_on = False
        print("\n  👋 Turning off. See you later!\n")
    elif choice == "report":
        print_report()
    elif choice in menu:
        drink = menu[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_coffee(choice, drink["ingredients"])
        line()
    else:
        error("Invalid option. Try espresso, latte, cappuccino, report or off.")
