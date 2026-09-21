import os

print("=" * 40)
print("        WELCOME TO THE AUCTION")
print("=" * 40)

bids = {}


def action():
    print("\n--- NEW BID ---")

    name_user = input("Enter your name: ")
    bid_user = int(input("Enter your bid: $"))

    return name_user, bid_user


while True:

    name_user, bid_user = action()

    bids[name_user] = bid_user

    print("\nBid registered successfully!")

    move_on = input("\nIs there another bidder? (yes/no): ").lower()

    if move_on == "yes":
        os.system("cls" if os.name == "nt" else "clear")

        print("=" * 40)
        print("        AUCTION IN PROGRESS")
        print("=" * 40)

    else:
        break


max_bid = 0
winner = ""

for name_user, bid_user in bids.items():

    if bid_user > max_bid:
        max_bid = bid_user
        winner = name_user


os.system("cls" if os.name == "nt" else "clear")

print("=" * 40)
print("           AUCTION CLOSED")
print("=" * 40)

print(f"\nWinner: {winner}")
print(f"Winning bid: ${max_bid}")

print("\nCongratulations!")
print("=" * 40)
