# ~~~~~ HELPER FUNCTIONS AND IMPORTS ~~~~~
import random

def buildDeck(numDecks=1):
    pass


def dealCard(deck):
    pass


def cardToString():
    pass


def handToString(hand, hideFirst=False):
    pass


def handValue(hand):
    pass


def playerTurn(deck, pHand, dHand):
    pass


def dealerTurn(deck, dHand):
    pass


def settleGame(pHand, dHand):
    pass


def displayTable(pHand, dHand, hideDealer=True):
    print("\n" + "=" * 50)
    print("Dealer's Hand:")
    if hideDealer:
        print(f"  {handToString(dHand, hideFirst=True)}")
    else:
        print(f"  {handToString(dHand)}  (value: {handValue(dHand)})")
    print("-" * 50)
    print("Your Hand:")
    print(f"  {handToString(pHand)}  (value: {handValue(pHand)})")
    print("=" * 50)


# ~~~~~ MAIN FUNCTION DEFINITION ~~~~~
def main():
    deck = buildDeck(4)
    playGame = True

    while playGame:
        deck = buildDeck(4)
        playerHand = [dealCard(deck), dealCard(deck)]
        dealerHand = [dealCard(deck), dealCard(deck)]

        displayTable(playerHand, dealerHand, True)

        if handValue(playerHand) == 21 or handValue(dealerHand) == 21:
            displayTable(playerHand, dealerHand, False)
            print(settleGame(playerHand, dealerHand))
        else:
            result = playerTurn(deck, playerHand, dealerHand)

            if result == "bust":
                displayTable(playerHand, dealerHand, False)
                print(settleGame(playerHand, dealerHand))
            else:
                dealerTurn(deck, dealerHand)
                displayTable(playerHand, dealerHand, False)
                print(settleGame(playerHand, dealerHand))

        print("\nPlay another round? (y/n): ")
        again = input(" --> ").lower()
        if again == "n" or again == "no":
            print("Thanks for playing!")
            playGame = False



# ~~~~~ MAIN CALL ~~~~~
main()