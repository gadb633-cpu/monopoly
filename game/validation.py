
def check_type(correct_player,board):
    if board[correct_player["location"]]["type"] =="property":
        return False
    else:
        return board[correct_player["location"]]["type"]
    
def check_is_prison(correct_player,board):
    if board[correct_player["location"]]["type"] == "prison":
        correct_player["prison"] = True
        return False
    return True
def check_in_prison(correct_player):
    return correct_player["prison"]
        
def check_move_start(new_location,location):
    if new_location == 0 or new_location <location:
        return True
    return False

def check_available(correct_player,board):
    if board[correct_player["location"]]["owner"] == None:
        return True
    return False
        

def check_balance(correct_player,payment):
    if correct_player["balance"] >=payment:
        return True
    return False

def location(board,player,steps):
    new_location = player["location"] + steps
    if new_location > len(board):
        new_location -=len(board)
    return new_location    
  
def check_owner(correct_player,board):
    if board[correct_player["location"]]["owner"] == correct_player["name"]:
        return False
    return True