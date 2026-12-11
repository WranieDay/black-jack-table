from card_moves import starting_hand, dlr_starting_hand, plr_hit, plr_stand, dlr_hit, ace_value, compare_hands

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

def new_game():
    plr_hand = starting_hand()
    d_hand = dlr_starting_hand()
    print('Your hand:', ', '.join(plr_hand))
    print(f'Dealer hand: {d_hand[0]}, Hidden Card')
    print(f'Your hand values: {sum(ace_value(plr_hand))}')
    plr_hit_or_stand(plr_hand, d_hand)

def plr_hit_or_stand(player_hand, dealer_hand):
    while True:
        choice = input("Do you want to hit or stand? (h/s): ").lower()
        if choice == 'h':
            player_hand = plr_hit(player_hand)
            total = sum(ace_value(player_hand))
            print('Your hand:', ', '.join(player_hand))
            print('Your hand values:', total)
            if total > 21:
                print("You busted!")
                return
        elif choice == 's':
            player_hand = plr_stand(player_hand)
            print("You chose to stand.")
            print('Dealer hand:', ', '.join(dealer_hand))
            while sum(ace_value(dealer_hand)) < 17:
                dealer_hand = dlr_hit(dealer_hand)
                print('Dealer hits:', ', '.join(dealer_hand))
            print('Dealer hand values:', sum(ace_value(dealer_hand)))
            print(compare_hands(player_hand, dealer_hand))
            return
        else:
            print("Invalid choice. Please enter 'h' to hit or 's' to stand.")
