import random


#making deck of cards
Hearts = ['2 ♡', '3 ♡', '4 ♡', '5 ♡', '6 ♡', '7 ♡', '8 ♡', '9 ♡', '10 ♡', 'J ♡', 'Q ♡', 'K ♡', 'A ♡']
Spades = ['2 ♠', '3 ♠', '4 ♠', '5 ♠', '6 ♠', '7 ♠', '8 ♠', '9 ♠', '10 ♠', 'J ♠', 'Q ♠', 'K ♠', 'A ♠']
Dimonds = ['2 ♦', '3 ♦', '4 ♦', '5 ♦', '6 ♦', '7 ♦', '8 ♦', '9 ♦', '10 ♦', 'J ♦', 'Q ♦', 'K ♦', 'A ♦']
Clubs = ['2 ♣', '3 ♣', '4 ♣', '5 ♣', '6 ♣', '7 ♣', '8 ♣', '9 ♣', '10 ♣', 'J ♣', 'Q ♣', 'K ♣', 'A ♣']

card_deck = [Hearts, Spades, Dimonds, Clubs]
#setting value of each card
rank_values = {'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9,'10':10,'J':10,'Q':10,'K':10,'A':11}

def card_value(card):
    rank = card.split()[0]
    return rank_values[rank]

def deck_values(card_deck):
    return [[card_value(card) for card in suit] for suit in card_deck]

#pulling 2 random cards for player and dealer

def starting_hand():
    plr_starting_hand = []
    for pulls in range(2):
        suit = random.choice(card_deck)
        pulled_card = random.choice(suit)
        plr_starting_hand.append(pulled_card)
    return plr_starting_hand

def dlr_starting_hand():
    d_starting_hand = []
    for pulls in range(2):
        suit = random.choice(card_deck)
        pulled_card = random.choice(suit)
        d_starting_hand.append(pulled_card)
    return d_starting_hand

def ace_value(hand):
    hand_values = [card_value(card) for card in hand]
    while sum(hand_values) > 21 and 11 in hand_values:
        ace_index = hand_values.index(11)
        hand_values[ace_index] = 1
    return hand_values


#setting up the hit and stand functions for the player
def plr_hit(player_hand):
    suit = random.choice(card_deck)
    pulled_card = random.choice(suit)
    player_hand.append(pulled_card)
    return player_hand

def plr_stand(player_hand):
    return player_hand

def dlr_hit(dealer_hand):
    suit = random.choice(card_deck)
    pulled_card = random.choice(suit)
    dealer_hand.append(pulled_card)
    return dealer_hand

def compare_hands(player_hand, dealer_hand):
    player_total = sum(ace_value(player_hand))
    dealer_total = sum(ace_value(dealer_hand))
    
    if player_total > 21:
        return "Player busts! Dealer wins."
    elif dealer_total > 21:
        return "Dealer busts! Player wins."
    elif player_total > dealer_total:
        return "Player wins!"
    elif dealer_total > player_total:
        return "Dealer wins!"
    else:
        return "It's a tie!"
