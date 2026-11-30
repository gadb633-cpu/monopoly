
def shaw_info_player(player):
    print("=== Monopoly ===")
    print(f'''{player["name"]}'s turn | Balance: {player["balance"]} NIS''')

def shaw_location(dice,index,board):
    print(f"Dice: {dice} | Landed on: {board[index]["name"]}")

def shaw_balances(players):
    for p in players:
        print(f'Balance: {p["name"]} | {p["balance"]} NIS')

def shaw_winner(players):
    print(f"the winner is: {players[0]["name"]} ,Congratulations!!!!")