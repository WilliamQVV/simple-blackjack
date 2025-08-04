import random
import time
deck_values = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'Jack': 10,
    'Queen': 10,
    'King': 10,
    'Ace': 11
}
deck = []
for card in deck_values.keys():
    deck.extend([card] * 4)
dealer_hand = []
user_hand = []
random.shuffle(deck)
print(deck)
number_cards_dealer = 0
number_cards_player = 0
def giving_hand_dealer():
    dealer_hand.append(deck.pop(0))
    global number_cards_dealer
    number_cards_dealer += 1

def giving_hand_user():
    user_hand.append(deck.pop(0))
    global number_cards_player
    number_cards_player += 1

def hit_user():
    global number_cards_player
    hit_choice = input("Do you want to hit? (y/n): ").lower()
    if hit_choice == 'y':
        giving_hand_user()
        print("Your new hand: ", user_hand)
        print("Dealer's Turn...")
        time.sleep(3)
    elif hit_choice == 'n':
        print("Dealer's Turn...")
        time.sleep(3)
    else:
        print("Input a valid answer...")
        hit_user()
def dealer_hit():
    dealer_score = 0
    global number_cards_dealer
    for i in range(number_cards_dealer):
        dealer_score += deck_values[dealer_hand[i]]
    if dealer_score < 17:
        print("Dealer Hit")
        giving_hand_dealer()
    else:
        print("Dealer does not hit...Players turn")
def calculate_scores():
    user_score = sum(deck_values[card] for card in user_hand)
    dealer_score = sum(deck_values[card] for card in dealer_hand)

    user_score = adjust_for_aces(user_hand, user_score)
    dealer_score = adjust_for_aces(dealer_hand, dealer_score)

    print("Your hand:", user_hand)
    print("Your score:", user_score)
    print("Dealer's hand:", dealer_hand)
    print("Dealer's score:", dealer_score)

    if user_score > 21:
        print("You busted! Dealer wins.")
    elif dealer_score > 21:
        print("Dealer busted! You win.")
    elif user_score > dealer_score:
        print("You win!")
    elif dealer_score > user_score:
        print("Dealer wins!")
    else:
        print("It's a tie!")
def adjust_for_aces(hand, score):
    ace_count = hand.count("Ace")
    while score > 21 and ace_count > 0:
        score -= 10
        ace_count -= 1
    return score
#How to Handle Ace’s Value in Code
#Treat every Ace as 11 initially to maximize the hand’s value.
#Calculate the total hand value.
#If the total is greater than 21 (bust) and you have one or more Aces counted as 11, convert one Ace from 11 to 1 and recalculate.
#Repeat step 3 for each Ace until the total is 21 or less, or you’ve converted all Aces to 1.


def main():
    global number_cards_dealer, number_cards_player
    print("Welcome to BlackJack ")
    for i in range(2):
        giving_hand_dealer()
    for i in range(2):
        giving_hand_user()
    print("Your Current Hand: ", user_hand)
    hit_user()
    dealer_hit()
    print("Number of card for dealer ", number_cards_dealer)
    print("Number of card for dealer ", number_cards_player)
    calculate_scores()
main()