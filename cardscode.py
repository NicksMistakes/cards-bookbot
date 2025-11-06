import sys

def get_card_text(path_to_file):
    with open(path_to_file) as f:
        cards_contents = f.read()
    return cards_contents
def card_reader(card_string):
    number_of_cards = len(card_string.split('\n'))
    print(f'Found {number_of_cards} total cards')
    return number_of_cards-1
def card_counter(card_string: str):
    temp_number=''
    print(type(card_string))
    card_count = {}
    for card in card_string:
        if card != '\n':
            temp_number = f"{temp_number}{card}"
        if card == '\n':
            if temp_number.isnumeric():
                if temp_number not in card_count:
                    card_count[temp_number] = 0
                card_count[temp_number] += 1
            elif temp_number.isalpha():
                card = card.lower()
                if temp_number not in card_count:
                    card_count[temp_number] = 0 
                card_count[temp_number] += 1
            temp_number=""
    return card_count
def card_sorter(card_sorter: dict):
    sorted_card = dict(sorted(card_sorter.items(), key=lambda item: item[0],reverse=True))
    for card in sorted_card:
        print(f'{card}: {sorted_card[card]}')
    return sorted_card
def cheater(sorted_card : dict):
    player_is_cheating : bool = False
    number_of_cards: int = 0
    if len(sorted_card) > 13:
            player_is_cheating = True
    for card in sorted_card:
        number_of_cards: int= number_of_cards + sorted_card[card]
    if number_of_cards != 52:
        player_is_cheating = True
    return player_is_cheating 
