import random
def creating_shuffled_deck_of_cards() -> list:
    cards = []
    for j in range(4):
        for i in range(2, 12):
            card = (i)
            cards.append(card)
    for j in range(12):
        card = 10
        cards.append(card)
    random.shuffle(cards)    
    return cards       
def creating_players(cards: list)-> list:
    player = []
    computer = []
    for i in range(2):
        card = take_a_card(cards)
        player.append(card)
        cards.remove(card)
        card = take_a_card(cards)
        computer.append(card)
        cards.remove(card)
    return players, computer

def take_a_card(cards: list)-> tuple:
    card = random.choice(cards)
    cards.remove(card)
    return card

def draw_or_stand() -> bool:
    while True:
        u_input = input("Draw_or_stand [d/s]  :").strip().lower()
        if u_input == 'd':
            return True
            
        elif u_input == 's':
            return False
    
def clculation_of_the_player_or_the_computer__hand(cards: list) -> bool:
    while True:
        if sum(cards) <= 21:
            return True
        for i, card in enumerate(cards):
            if card == 11:
                cards[i] = 1
                break
        if sum(cards) > 21:
            return False

def drawing_a_card_for_the_computer(computer_cards: list) -> bool:
    if sum(computer_cards) <= 17:
        return True
    return False

def check_there_black_jack(hand: list) -> bool:
    if sum(hand) >= 21:
        return False
    return True    
