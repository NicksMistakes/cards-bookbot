import sys
from cardscode import *

if __name__ == "__main__":
    #sys.argv.append('cards/cards.txt')
    if len(sys.argv) != 2:
        print(f'Usage: python3 main.py <path_to_cards-book>')
        sys.exit(1)
    txt: str = get_card_text(f'{sys.argv[1]}')
    cards: dict = card_counter(txt)
    number_of_cards: int = card_reader(txt)
    sorted_deck: dict = card_sorter(cards)
    is_cheating: bool = cheater(sorted_deck)

    print("============ CARDS-BOOK ============")
    print("Analyzing card found at cards/cards.txt")
    print("----------- Card Count ----------")
    print(f'Found {number_of_cards} total words')
    print("--------- Cards Numbers Count -------")
    print(f'{sorted_deck}')
    print("If Player Is Cheating, It Will Return True, If They Aren't, It Will Return False")
    if is_cheating == True:    
        print("Player Is Cheating")
    else:
        print("Player Is Not Cheating")
