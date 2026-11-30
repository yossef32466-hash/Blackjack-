from functions import drawing_a_card_for_the_computer, check_there_black_jack, creating_shuffled_deck_of_cards, creating_players, take_a_card, draw_or_stand, clculation_of_the_player_or_the_computer__hand
def start_game():
        print("===Blackjack===")
        CARDS = creating_shuffled_deck_of_cards()
        player, computer = creating_players(CARDS)
        while True:
            print(f"yure_hand: {player}, total = {sum(player)}")
            if not check_there_black_jack(player):
                print("Loser, you lost. ")
            if not check_there_black_jack(computer):
                print("Computer loser, is lost. ")    
            choice = draw_or_stand()
            if choice:
                card = take_a_card(CARDS)
                print(f"Yure drew: {card}")
                player.append(card)
                print(f"yure_hand: {player}, total = {sum(player)}")
            if not choice:
                print("Loser, you lost.")
                break
            if not clculation_of_the_player_or_the_computer__hand(player):
                print("Loser, you lost.")
                break
            print("Computer's trun")
            print(f"Computer hand: {computer}, total = {sum(computer)}")
            if not drawing_a_card_for_the_computer(computer):
                print("The computer lost.")
                break
            card = take_a_card(CARDS)
            print(f"Computer's draws:  {card}")
            computer.append(card)
            print(f"Computer hand: {computer}, total = {sum(computer)}")

if __name__ == "__main__":
    start_game()