from card_moves import card_deck, plr_starting_hand, dlr_starting_hand, plr_hand_values, dlr_hand_values, plr_hit, plr_stand, card_value, dlr_hit, ace_value

def replay():
    while True:
        choice = input("Do you want to play again? (y/n): ").lower()
        if choice == 'y':
            return True
        elif choice == 'n':
            print("Thanks for playing!")
            return False
        else:
            print("Invalid choice. Please enter 'y' to play again or 'n' to exit.")

def plr_hit_or_stand(player_hand):
    while True:
        choice = input("Do you want to hit or stand? (h/s): ").lower()
        if choice == 'h':
            player_hand = plr_hit(player_hand)
            print('Your hand:', ', '.join(player_hand))
            print('Your hand values:', sum([card_value(card) for card in player_hand]))
            if sum([card_value(card) for card in player_hand]) > 21:
                print("You busted!")
                replay()
        elif choice == 's':
            player_hand = plr_stand(player_hand)
            print("You chose to stand.")
            break
        else:
            print("Invalid choice. Please enter 'h' to hit or 's' to stand.")
    return player_hand

plr_hit_or_stand(plr_starting_hand)