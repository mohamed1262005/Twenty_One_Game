import time 
import random 
import os 

def clear_screen ():
    os.system("cls" if os.name == "nt" else "clear" )

def deal_cards ():
    """بيرجع رقم عشوائي """
    cards =[11,2,3,4,5,6,7,8,9,10,10,10,10]
    card =random.choice(cards)
    return card


def calculate_score(cards):
    """تاخد قيمة من الكروت وترجع المجموع"""
    # هل حصل علي بلاك جاك
    if sum(cards) == 21 and len(cards) == 2 :
        return 0
    # هل كروت المستخدم اكبر من 21ومعاه 11

    if 11 in cards and sum(cards) >21 :
        cards.remove(11)
        cards.append(1)

    return sum(cards)

def compare(user_score,computer_score):
    results = {
        "draw":"Draw 😌 \n\n",
        "user_over":"You went over 21, Sorry 🧐\n\n",
        "computer_over" :"Computer went over 21 ,You win 🤩\n\n",
        "user_21" :"You won with a blackjack 😎🔥\n\n",
        "computer_21":"Sorry ,Computer had a blackjack 🤣🤣\n\n",
        "user_win":"You win 🥰\n\n ",
        "user_lose":"You lose 😳\n\n",

    }
    if user_score == computer_score :
        return results["draw"]
    elif user_score > 21 :
        return results["user_over"]
    elif computer_score > 21 :
        return results["computer_over"]
    elif user_score == 0 :
        return results["user_21"]
    elif computer_score == 0 :
        return results ["computer_21"]
    elif user_score > computer_score :
        return results["user_win"] 
    else:
        return results["user_lose"]
    

def game():
    
    # طريقة استخدام list comprehension
    user_cards =[deal_cards() for _ in range(2)]
    computer_cards =[deal_cards() for _ in range(2)]
    game_continue =True
    while game_continue :
        user_score = calculate_score(user_cards)
        computer_score =calculate_score(computer_cards)
        print(f"\n\n\nYou are cards {user_cards} ,Current score is {sum(user_cards)}")
        print(f"Computer's first card is {computer_cards[0]}")
        if user_score == 0 or computer_score == 0 or user_score >21 or computer_score >21 :
            game_continue = False 
        else:
            user_needs_another_card =input("Get another card ?(y,n):").lower()
            if user_needs_another_card == "y":
                user_cards.append(deal_cards())

            else:
                game_continue = False

    while computer_score != 0 and computer_score < 17 :
        computer_cards.append(deal_cards())
        computer_score =calculate_score(computer_cards)
    print(f"Your final hand :{user_cards} with score {user_score}")
    print(f"Computer's final hand :{computer_cards} with score {computer_score}")
    print(compare(user_score=user_score,computer_score=computer_score))



while input("Choose a game to start ...\n\n1-Sanak \n2-Twenty one \n3-Froggy\n").lower() == "twenty one":
    time.sleep(2)
    print("Plaese Wit.................")
    time.sleep(3)
    clear_screen()
    game()

