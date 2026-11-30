from display.shaw_menus import shaw_info_player,shaw_location
from inputs.inputs import  get_str
import random
from game.validation import location,check_move_start,check_type,check_available,check_balance,check_owner,check_in_prison,check_is_prison

def play_turn(correct_player,board,players):
    shaw_info_player(correct_player)
    get_str("Press Enter to roll")
    steps = rolling_dice()
    correct_location = (location(board,correct_player,steps) -1)
    shaw_location(steps,correct_location,board)
    if check_move_start(correct_location,correct_player["location"]):
        correct_player["balance"] +=200
    correct_player["location"] = correct_location   
    if check_in_prison(correct_player):
        print("you in a prison!!!")
        correct_player["prison"] = False
        return True
    if check_is_prison(correct_player,board) == False:
        return True
    type_location = check_type(correct_player,board)
    if type_location !=False:
        if len(board[correct_location]) ==2:
            return True
        if check_balance(correct_player,board[correct_location]["amount"]) == False:
            return False
        else:
            pay_tax(correct_player,board)
            return True
    if check_available(correct_player,board):
        if check_balance(correct_player,board[correct_location]["price"]) == False:
            print("you cant to pay!!")
            return True
        else:
            return pay_property(correct_player,board)
    if check_owner(correct_player,board) == False:
        print("it's your!!") 
        return True
    if check_balance(correct_player,board[correct_location]["price"]) == False:
        return False
    payment(correct_player,board,players)
    return True                

def rolling_dice():
    num1 = random.randint(1,6)
    num2 = random.randint(1,6)
    return num1+num2
    
def payment(correct_player,board,players):
    for p in players:
        if board[correct_player["location"]]["owner"] == p["name"]:
            p["balance"] += board[correct_player["location"]]["rent"]
            print(f"{correct_player["name"]} paid {p["name"]} {board[correct_player["location"]]["rent"]} NIS in rent.")
    correct_player["balance"]  -= board[correct_player["location"]]["rent"]
    
def pay_property(correct_player,board):
    while True:
        answer = get_str("you wont to pay? [y,n]").lower()
        match answer:
            case "y":
                board[correct_player["location"]]["owner"] = correct_player["name"]
                correct_player["balance"] -=board[correct_player["location"]]["price"]
                print(f"{correct_player["name"]} bought {board[correct_player["location"]]["name"]}.")
                return True
            case "n":
                return True
            case _:
                print("only y or n !!")
    

def pay_tax(correct_player,board):
    correct_player["balance"] -= (board[correct_player["location"]]["amount"])