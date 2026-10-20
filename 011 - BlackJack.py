import random
import os


def intro():
    print(
    r"""
 ____  _            _        _            _    
| __ )| | __ _  ___| | __   | | __ _  ___| | __
|  _ \| |/ _` |/ __| |/ /   | |/ _` |/ __| |/ /
| |_) | | (_| | (__|   < | |_| | (_| | (__|   < 
|____/|_|\__,_|\___|_|\_\ \___/ \__,_|\___|_|\_\
╔══════════════════════════════════════════════╗
║                                              ║
║              ♠  BLACKJACK  ♠               ║
║                                              ║
║           Beat the dealer. Get 21.           ║
║                                              ║
╚══════════════════════════════════════════════╝
Wellcome to BlackJack game!"""
)


deck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4

def clear_screen():
    os.system("cls" if os.name == "int" else "clear")


def new_deck():
    random_deck = deck.copy()
    return random_deck

def shuffle_deck(random_deck):
    random.shuffle(random_deck)
    return random_deck


def deliver_card(random_deck):
    card = random_deck.pop()
    return card


def calculate_score(hand):
    score = sum(hand)

    while score > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        score = sum(hand)

    return score


def player_turn(random_deck, player_hand):

    while True:

        player_score = calculate_score(player_hand)

        print(f"Your cards: {player_hand}")
        print(f"Your score: {player_score}")

        if player_score > 21:
            print("You are out!")
            return

        decision = input("Hit or Stand? (H/S)").upper()

        if decision == "H":

            new_card = deliver_card(random_deck)
            player_hand.append(new_card)

        elif decision == "S":

            return

        else:

            print("Invalid option!")


def dealer_turn(random_deck, dealer_hand):
    dealer_score = calculate_score(dealer_hand)

    while dealer_score < 17:

        new_card = deliver_card(random_deck)
        dealer_hand.append(new_card)

        dealer_score = calculate_score(dealer_hand)


def check_winner(player_hand, dealer_hand):
    player_score = calculate_score(player_hand) 
    dealer_score = calculate_score(dealer_hand)

    print("\n" + "=" * 40)
    print("              FINAL RESULT")
    print("=" * 40)

    print(f"\nYour cards: {player_hand}")
    print(f"Your score: {player_score}")


    print(f"\nDealer cards: {dealer_hand}")
    print(f"Dealer score: {dealer_score}")

    print()


    if player_score > 21:
        
        print("Dealer wins!")

    elif dealer_score > 21:

        print("You win!")

    elif player_score > dealer_score:

        print("You win!")

    elif dealer_score > player_score:

        print("Dealer wins!")

    else:
        print("Draw!")


def play_game():

    random_deck =  new_deck()
    random_deck = shuffle_deck(random_deck)

    player_card1 = deliver_card(random_deck)
    player_card2 = deliver_card(random_deck)

    player_hand = [player_card1, player_card2]

    dealer_card1 = deliver_card(random_deck)
    dealer_card2 = deliver_card(random_deck)

    dealer_hand = [dealer_card1, dealer_card2]

    intro()

    print(f"\nYour cards: {player_hand}")
    print(f"Dealer first card: {dealer_card1}")

    player_turn(random_deck, player_hand)

    player_score = calculate_score(player_hand)

    if player_score <= 21:
        print(f"\nDealer reveals: {dealer_hand}")

        dealer_turn(random_deck, dealer_hand)

    check_winner(player_hand, dealer_hand)


while True:

    clear_screen()

    play_game()

    play_again = input("\nPlay again? (yes/no): ").upper()

    if play_again != "YES":
        
        print("Thanks for playing!")
        break
