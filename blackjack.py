import random

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4


class Deck:
    def __init__(self, numberlist):
        self.numberlist = numberlist

    def shuffleDeck(self):
        newDeck = random.sample(self.numberlist, k=len(numbers))
        return newDeck


class Cards:
    def __init__(self, deck):
        self.deck = deck
        self.userCards = []

    def flipCards(self):
        cardsum = 0
        for i in range(len(self.userCards)):
            cardsum += self.userCards[i]
        return cardsum

    def addCard(self):
        self.userCards.append(self.deck[0])
        del self.deck[0]


x = Deck(numbers)
gameDeck = x.shuffleDeck()

player = Cards(gameDeck)
player.addCard()
player.addCard()

print(player.flipCards())

dealer = Cards(gameDeck)
dealer.addCard()
dealer.addCard()

running = True

while running:
    continuegame = input("Hit or stand? (H/S)")
    playersum = player.flipCards()
    dealersum = dealer.flipCards()

    if continuegame.lower() == "h":
        player.addCard()
        playersum = player.flipCards()
        print(playersum)
        if playersum > 21:
            print(f"Player: {playersum} Dealer: {dealersum} | Game Lost. Went over 21.")
            running = False
            break
        elif playersum == 21:
            print(f"Player: {playersum} Dealer: {dealersum} | Game won. Exactly 21.")
            running = False
            break
        else:
            continue
    else:
        while dealersum < 17:
            dealer.addCard()
            dealersum = dealer.flipCards()
            print(dealersum)

        if dealersum > 21:
            print(f"Player: {playersum} Dealer: {dealersum} | Game won.")
        elif playersum > dealersum:
            print(f"Player: {playersum} Dealer: {dealersum} | Game won.")
        elif playersum < dealersum:
            print(f"Player: {playersum} Dealer: {dealersum} | Game lost.")
        else:
            print(f"Player: {playersum} Dealer: {dealersum} | Game tie.")
            break
