# ~~~~~ HELPER FUNCTIONS AND IMPORTS ~~~~~
import random

def buildDeck(numDecks=1):
    ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    suits = ["Hearts", "Clubs", "Diamonds", "Spades"]
    deck = []
    for _ in range(numDecks):
        for suit in suits:
            for rank in ranks:
                deck.append((rank, suit))
    random.shuffle(deck)
    return deck


def dealCard(deck):
    return deck.pop(0)


def cardToString(card):
    return f"({card[0]} of {card[1]})"


def handToString(hand, hideFirst=False):
    if not hand:
        return ""
    if hideFirst:
        shown = ["(?? of ??)"] + [cardToString(card) for card in hand[1:]]
        return " ".join(shown)
    return " ".join(cardToString(card) for card in hand)


def handValue(hand):
    total = 0
    aces = 0
    for rank, suit in hand:
        if rank in ["J", "Q", "K"]:
            total += 10
        elif rank == "A":
            total += 11
            aces += 1
        else:
            total += int(rank)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def playerTurn(deck, pHand, dHand):
    turn = True
    while turn:
        value = handValue(pHand)
        if value > 21:
            return "bust"
        else:
            print("(H)it or (S)tand: ")
            move = input(" --> ").lower()
            if move in ["h", "hit"]:
                pHand.append(dealCard(deck))
                displayTable(pHand, dHand, True)
            elif move in ["s", "stand"]:
                turn = False
            elif move == ["c", "cheat"]:
                remainder = 21 - value
                if remainder == 1:
                    pHand.append(("Ace", "Diamonds"))
                else:
                    pHand.append((str(remainder), "Diamonds"))
                caught = random.randint(1, 4)
                if caught == 1:
                    return "bust"
                else:
                    displayTable(pHand, dHand, True)
            else:
                print("Invalid choice - try again!")
    return "done"


def dealerTurn(deck, dHand):
    while handValue(dHand) < 17:
        dHand.append(dealCard(deck))


def settleGame(pHand, dHand):
    pValue = handValue(pHand)
    dValue = handValue(dHand)

    outcomes = {"win": f"You win with a score of {pValue}!",
                "lose": f"You lose - the dealer wins with a score of {dValue}!",
                "winDraw": f"You tied the dealer with {pValue} but had less cards in hand!",
                "loseDraw": f" You lose - you tied the dealer with {pValue} but they had fewer cards!",
                "draw": f"Against all odds, you managed to draw with the dealer!"
                }

    if pValue > 21:
        result = "lose"
    elif dValue > 21:
        result = "win"

    elif pValue == 21 and dValue != 21:
        result = "win"
    elif dValue == 21 and pValue != 21:
        result = "lose"

    elif pValue > dValue:
        result = "win"
    elif dValue > pValue:
        result = "lose"

    elif len(pHand) <  len(dHand):
        result = "winDraw"
    elif len(dHand) < len(pHand):
        result = "loseDraw"
    else:
        result = "draw"

    return outcomes[result]



    # if pValue == 21 and dValue == 21:
    #     if len(pHand) < len(dHand):
    #         return "You win - congratulations!"
    #     elif len(dHand) < len(pHand):
    #         return "You lose - sorry, try again!"
    #     else:
    #         return "Draw!"
    # elif pValue == 21:
    #     return "You win - congratulations!"
    # elif dValue == 21:
    #     return "You lose - sorry, try again!"
    # elif pValue > 21:
    #     return "You lose - sorry, try again!"
    # elif dValue > 21:
    #     return "You win - congratulations!"
    # else:
    #     if len(pHand) < len(dHand):
    #         return "You win - congratulations!"
    #     elif len(dHand) < len(pHand):
    #         return "You lose - sorry, try again!"
    #     else:
    #         return "Draw!"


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