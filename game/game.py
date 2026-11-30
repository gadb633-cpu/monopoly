from inputs.inputs import get_str
from game.players import add_player
from game.turn import play_turn
from display.shaw_menus import shaw_balances

def start_game(board):
    players = []
    player1 = get_str("player1 enter your name")
    player2 = get_str("player2 enter your name")
    add_player(player1,players)
    add_player(player2,players)
    i=0
    while True:
        correct_player = players[i]
        if play_turn(correct_player,board,players) == False:
            print("end")
            break
        else:
            if i == 0:
                i=1
            else:    
                i = 0
        shaw_balances(players)         