from card_moves import card_deck, plr_starting_hand, dlr_starting_hand, plr_hand_values, dlr_hand_values

def hit(player_hand):
    suit = random.choice(card_deck)
    pulled_card = random.choice(suit)
    player_hand.append(pulled_card)
    return player_hand
    print('Your hand:', ', '.join(player_hand))