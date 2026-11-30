from inputs.inputs import get_str
from game.players import add_players
from game.turn import play_turn
from display.shaw_menus import shaw_balances,shaw_winner

def start_game(board):
    players = []
    add_players(players)
    i=0
    while True:
        if len(players) == 1:
            shaw_winner(players)
            break
        correct_player = players[i]
        if play_turn(correct_player,board,players) == False:
            players.pop(i)
            print("player out!!!")
            continue
        else:
            if (len(players)-1) == i:
                i = 0
            else:
                i+=1
        shaw_balances(players)