from inputs.inputs import get_str
from game.players import add_players
from game.turn import play_turn
from display.shaw_menus import shaw_balances,shaw_winner

def start_game(board):
    players = []
    add_players(players)
    while True:
        if len(players) == 1:
            shaw_winner(players)
            break
        if play_turn(players[0],board,players) == False:
            players.pop(0)
            print("player out!!!")
            continue
        else:
            p = players.pop(0)
            players.append(p)
        shaw_balances(players)